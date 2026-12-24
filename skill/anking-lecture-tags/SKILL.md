---
name: anking-lecture-tags
description: Tag AnKing Step Deck notes by JHU course lecture - pull lectures from Canvas, match them in AnkiHub Smart Search, publish the JHU_XF_Claude optional tags and a shareable script. Use when asked to tag, organize or map Anki cards to a course, module or lecture set, or to make a new tag script for friends.
---

# AnKing lecture tags

Output: tags on AnKing notes, published to the user's AnkiHub optional tag group `JHU_XF_Claude`, plus two scripts in the GitHub repo `xagrosf/Anking_JHU_XF_Claude` that others can run.

Tag layout: `JHU_XF_Claude::<Year>::<Block>::<Course>::<NN_Lecture_Name>`, e.g. `M1::OSFM::NSS::01_Neuroanatomy_Overview` (the AnkiHub copy is prefixed `AnkiHub_Optional::`).

## 0. Scope

Settle, from the request or by asking once: course and module/week, Year/Block/Course levels, and whether labs count. When adding to a course already tagged, continue its lecture numbering so names stay unique.

## 1. Get the lectures

If the lecture files are already in the claude.ai Project, use those. Otherwise get them from Canvas in the user's signed-in browser; see `references/canvas.md`.

Keep all working files (slides, PDFs, ID files) in a scratch folder **outside the repo**.

Build a table first: number, lecture name, file, source. Compare it with the course schedule and list any lecture without a file. Ask before downloading, naming the files and total size. Read only on Canvas.

## 2. Match in AnkiHub Smart Search

At app.ankihub.net, AnKing Step Deck, Smart Search. For each lecture: upload the PDF, take the "close matches", use "Copy selected Note IDs" (`nid:...`).

- Before the first upload, tell the user that course slides go to AnkiHub, a third party, and get a yes.
- PPTX: convert to PDF first. Over about 3.8 MB: compress the images, and if still too big run `scripts/text_pdf.py`; record which lectures lost figures.
- Do not add anything to the study queue.
- Save each lecture's copied text unchanged to `<work>/ids/<NN_Name>.txt` (empty file if no matches). Never retype IDs. If reading it from the page with `javascript_tool`, output is cut at about 1,000 characters: return it in chunks and check the count.
- Flag sets over ~100 as broad and under 4 as thin.

## 3. Build the scripts

    python3 scripts/build.py <work>/ids --levels M1::OSFM::NSS --slug nss_module2 --out <repo>/M1/OSFM/NSS

This writes `<slug>_anki_tags.py` (AnkiHub) and `<slug>_tags_no_ankihub.py` (plain). Each count must equal what Smart Search showed. To move tags to a new layout, add `--remove-levels <old levels>`.

## 4. Tag and publish from Anki desktop

See `references/anki-desktop.md`. Publishing is live to subscribers: always show per-lecture counts, group name and note total, then get a yes. A request to make a script is not a yes to publish.

## 5. Update the repo

Stage files by name, never `git add .`, and read `git diff --cached --stat` before committing. Only scripts and docs go in: no slides, extracted text, images, ID files or decks. The repo is public: get a yes before pushing. Each class has its own folder, `<Year>/<Block>/<Course>/` (e.g. `M1/OSFM/NSS/`), with one pair of scripts per module (`<course>_module<N>`). Add the pair and its totals to the tables in README.md and SETUP_WITH_CLAUDE.md, keeping earlier ones listed. If this skill changed, update `skill/` too.

## 6. Report

Counts, lectures with no or thin matches, anything not hand-checked, and the share link https://app.ankihub.net/deck_extensions/1002/details/ (subscribers need AnkiHub; others use the no-AnkiHub script).
