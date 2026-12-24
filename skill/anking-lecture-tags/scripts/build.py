#!/usr/bin/env python3
"""Build the two Anki tagging scripts from Smart Search results.

matches: a folder of <lecture>.txt files, each the raw "Copy selected Note IDs" text,
or a JSON file {"lecture": "nid:1,2,3" or [1,2,3], ...}. An empty entry means no matches.
"""
import argparse, json, pathlib, re

SAFE = re.compile(r"[A-Za-z0-9_\-]+")

TEMPLATE = '''# {header}
from aqt import mw

LECTURES = {lectures}
PREFIX = "{prefix}"
REMOVE_PREFIXES = {remove}  # old layouts to remove from these notes
ALLOW_MISSING = {allow_missing}

found = {{n: list(mw.col.find_notes("nid:" + ",".join(map(str, ids)))) for n, ids in LECTURES.items()}}
for name, ids in LECTURES.items():
    print(name, len(found[name]), "of", len(ids))
total = sum(map(len, found.values()))
listed = sum(map(len, LECTURES.values()))
print("TOTAL", total, "of", listed)

if total == listed or (ALLOW_MISSING and total):
    for name, nids in found.items():
        if nids:
            for old in REMOVE_PREFIXES:
                mw.col.tags.bulk_remove(nids, old + name)
            mw.col.tags.bulk_add(nids, PREFIX + name)
    mw.reset()
    print("TAGGED")
else:
    print("NOTHING CHANGED: notes are missing")
'''

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise SystemExit("duplicate lecture name in JSON")
    return dict(pairs)

def parse_ids(name, value):
    if isinstance(value, str):
        value = value.strip().removeprefix("nid:")
        value = [v for v in re.split(r"[,\s]+", value) if v]
    if not isinstance(value, list):
        raise SystemExit(f"{name}: expected a list or nid: string")
    out = []
    for v in value:
        if not re.fullmatch(r"\d{13}", str(v)):
            raise SystemExit(f"{name}: not a note ID: {v!r}")
        out.append(int(v))
    return list(dict.fromkeys(out))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("matches")
    ap.add_argument("--levels", required=True, help="e.g. M1::OSFM::NSS")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--out", default=".")
    ap.add_argument("--group", default="JHU_XF_Claude")
    ap.add_argument("--remove-levels", action="append", default=[], help="old layout to remove, e.g. M1")
    ap.add_argument("--force", action="store_true", help="overwrite existing scripts")
    a = ap.parse_args()

    names = [a.group, a.slug] + a.levels.split("::") + [p for r in a.remove_levels for p in r.split("::")]
    for part in names:
        if not SAFE.fullmatch(part):
            ap.error(f"bad name: {part!r}")

    src = pathlib.Path(a.matches)
    if src.is_dir():
        raw = {p.stem: p.read_text() for p in sorted(src.glob("*.txt"))}
    else:
        raw = json.loads(src.read_text(), object_pairs_hook=no_duplicates)

    lectures, empty = {}, []
    for name, value in raw.items():
        if not SAFE.fullmatch(name):
            ap.error(f"bad lecture name: {name!r}")
        ids = parse_ids(name, value)
        if ids:
            lectures[name] = ids
        else:
            empty.append(name)
    if not lectures:
        ap.error("no note IDs")

    out = pathlib.Path(a.out)
    anki = out / f"{a.slug}_anki_tags.py"
    plain = out / f"{a.slug}_tags_no_ankihub.py"
    if not a.force and (anki.exists() or plain.exists()):
        ap.error("output exists; use --force or another --slug")

    body = "{\n" + "".join(f"    {n!r}: {v},\n" for n, v in lectures.items()) + "}"
    out.mkdir(parents=True, exist_ok=True)
    for path, ns, allow, header in (
        (anki, "AnkiHub_Optional::", False,
         "Tags AnKing notes by lecture (AnkiHub optional tag layout). Run in Anki's debug console."),
        (plain, "", True,
         "For decks NOT synced by AnkiHub (AnkiHub sync can drop plain tags: subscribers should use the tag group)."),
    ):
        base = f"{ns}{a.group}::"
        text = TEMPLATE.format(header=header, lectures=body, prefix=f"{base}{a.levels}::",
                               remove=[f"{base}{r}::" for r in a.remove_levels], allow_missing=allow)
        compile(text, str(path), "exec")
        path.write_text(text)

    for n, v in lectures.items():
        print(n, len(v))
    print("matches", sum(map(len, lectures.values())), "unique", len({i for v in lectures.values() for i in v}))
    print("no matches:", ", ".join(empty) or "none")

if __name__ == "__main__":
    main()
