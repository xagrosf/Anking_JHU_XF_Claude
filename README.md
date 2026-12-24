# Anking_JHU_XF_Claude

Scripts that tag AnKing Step Deck notes by JHU SOM lecture and publish the tags as the AnkiHub optional tag group `JHU_XF_Claude`.

| Script | Covers | Result (2026-12-23) |
|---|---|---|
| `nss/nss_m1_anki_tags.py` | NSS Module 1 (Neuroanatomy) | 26 lecture tags, 503 unique notes |

Tag format: `AnkiHub_Optional::JHU_XF_Claude::M1::OSFM::NSS::<NN_Lecture_Name>`

## 1. Match lectures to notes (AnkiHub web)

1. At app.ankihub.net, open Smart Search for the AnKing Step Deck.
2. Upload one lecture PDF and take the "close matches".
3. Use "Copy selected Note IDs", which gives a `nid:...` list.
4. Repeat for each lecture.

The upload limit is about 3.8 MB. Lectures 01, 02, 06, 13 and 18 were over it and were rebuilt as text-only PDFs, so their figures did not inform the matching.

Module 1: 27 lectures searched. 19 (Clinical Reasoning) returned nothing. 662 lecture-note matches, 503 unique notes (a note can carry several lecture tags).

## 2. Put the IDs in the script

The `data` block holds one line per lecture:

    01_Neuroanatomy_Overview:1484101545128,1481771477657,...

For a new module, copy the script, replace the `data` lines and change `PREFIX` to match the course. The script also removes the earlier flat `M1::<lecture>` tags and clears unused tags.

## 3. Create the tag group (once)

AnkiHub web: My decks > Optional tags > New tag group. Deck: AnKing Step Deck. Name: `JHU_XF_Claude`. Already done; skip for later modules.

## 4. Tag the notes (Anki desktop, macOS)

1. Sync, then File > Create Backup.
2. Press Cmd+Shift+; to open the debug console.
3. Run, adjusting the path to where the script is:

        exec(open('/Users/xagros/Downloads/Anking_JHU_XF_Claude/nss/nss_m1_anki_tags.py').read())

   Press Cmd+Return.
4. Each output line reads `<lecture> <found> of <listed>`. The two numbers should be equal.

## 5. Submit the tags to AnkiHub

1. Browse > click `AnkiHub_Optional > JHU_XF_Claude` in the sidebar.
2. Switch to Notes view, click one row, then Cmd+A.
3. Right-click > AnkiHub: Suggest Optional Tags.
4. **All your tag groups start out selected. Click `JHU_XF_Claude` so it is the only one highlighted.** Otherwise you also submit to other people's groups.
5. Tick "Submit without review" (tags go live immediately), then Submit Suggestions.
6. Sync.

## 6. Verify

AnkiHub web: My decks > Optional tags > JHU_XF_Claude. The list shows 10 notes per page. For Module 1 it had 51 pages with 3 on the last, 503 notes.

## Caveats

- Matches come from Smart Search and were not hand-reviewed.
- `13_Brainstem_Cranial_Nerves` (133 notes) is very broad.
- `08_Synaptic_Plasticity` (1), `17_Hippocampus_Amygdala` (2) and `04_Microglia` (3) are probably incomplete.
- Labs and Modules 2-4 are not tagged.
- Restoring an Anki backup only affects the local collection, not tags already submitted to AnkiHub. Removing submitted tags has not been tried.

## Share the tags

Others don't need the script. Send them the group link and have them subscribe, then sync Anki:
https://app.ankihub.net/deck_extensions/1002/details/

They need an AnkiHub account and the AnKing Step Deck. Not yet tested from a second account.

## Without AnkiHub

See [SETUP_WITH_CLAUDE.md](SETUP_WITH_CLAUDE.md), which uses `nss/nss_m1_tags_no_ankihub.py`.
