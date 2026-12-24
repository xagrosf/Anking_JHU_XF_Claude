# Add the lecture tags without AnkiHub

For anyone who has the AnKing Step Deck in Anki desktop **and does not sync it with AnkiHub**.

> **If you subscribe to the deck on AnkiHub, do not run these scripts.** A later AnkiHub sync can remove the tags. Subscribe to the [tag group](https://app.ankihub.net/deck_extensions/1002/details/) instead.

## Scripts

| Class | Script | Expected TOTAL |
|---|---|---|
| NSS Module 1 | `M1/OSFM/NSS/nss_module1_tags_no_ankihub.py` | 662 (503 unique notes) |

## For you

Download the script you want to your Downloads folder, then tell Claude:

> Follow SETUP_WITH_CLAUDE.md from https://github.com/xagrosf/Anking_JHU_XF_Claude to add the NSS Module 1 lecture tags to my AnKing deck.

## For Claude

Goal: add `JHU_XF_Claude::...` lecture tags to the user's existing notes.

Rules:
- First ask whether they sync the deck with AnkiHub. If yes, stop and point them to the tag group.
- Read the script before running it and tell the user what it does.
- It changes tags only (adds lecture tags, and removes this project's older flat ones). Never edit, delete, suspend or reschedule cards.
- Ask before changing their collection. Do not use AnkiHub.
- If you cannot control their computer, walk them through the steps.

Steps:
1. In Anki, File > Create Backup.
2. Open the debug console: Cmd+Shift+; (Mac) or Ctrl+Shift+; (Windows).
3. Run, with the real path:

       exec(open('/Users/NAME/Downloads/nss_module1_tags_no_ankihub.py', encoding='utf-8').read())

   Press Cmd+Return (Mac) or Ctrl+Return (Windows).
4. Read the output: each line is `<lecture> <found> of <listed>`, then TOTAL.
   - All or nearly all found: done.
   - Many missing: their deck is a different version. Report which lectures are short.
   - `NOTHING CHANGED`: note IDs don't match this deck.
5. Browse > Tags > JHU_XF_Claude to check.

To undo: in Browse's sidebar, delete the `JHU_XF_Claude` tag.

Tested against a stand-in for Anki, not on a non-AnkiHub copy of the deck.
