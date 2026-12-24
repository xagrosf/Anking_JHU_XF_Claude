# Add the NSS Module 1 lecture tags (no AnkiHub needed)

For anyone who already has the AnKing Step Deck in Anki desktop.

## For you

Download `nss/nss_m1_tags_no_ankihub.py` to your Downloads folder, then tell Claude:

> Follow SETUP_WITH_CLAUDE.md from https://github.com/xagrosf/Anking_JHU_XF_Claude to add the lecture tags to my AnKing deck.

Or do the steps below yourself.

## For Claude

Goal: add tags `JHU_XF_Claude::M1::OSFM::NSS::<lecture>` to the user's existing AnKing notes.

Rules:
- Read the script before running it, and tell the user what it does.
- Only add tags. Do not edit, delete, suspend or reschedule cards.
- Ask the user before changing their collection.
- Do not sign in to, subscribe to or submit anything on AnkiHub.
- If you cannot control their computer, walk them through the steps instead.

Steps:
1. In Anki, File > Create Backup.
2. Open the debug console: Cmd+Shift+; (Mac) or Ctrl+Shift+; (Windows).
3. Run, with the real path to the downloaded script:

       exec(open('/Users/NAME/Downloads/nss_m1_tags_no_ankihub.py', encoding='utf-8').read())

   Press Cmd+Return (Mac) or Ctrl+Return (Windows).
4. Read the output. Each line is `<lecture> <found> of <listed>`, then a TOTAL out of 662 (a note can count under several lectures; 503 unique notes).
   - All or nearly all found: done.
   - Many missing: their deck is a different version. Report which lectures are short.
   - TOTAL 0: note IDs don't match this deck. Stop; nothing was tagged.
5. Browse > Tags > JHU_XF_Claude to check.

To undo: in Browse, right-click the `JHU_XF_Claude` tag in the sidebar and delete it.

## Caveats

Matches were made automatically with AnkiHub Smart Search and not hand-reviewed. The brainstem / cranial nerves set is very broad, and a few lectures have only 1-3 notes. Tested on an AnkiHub-synced deck only, not on other copies.
