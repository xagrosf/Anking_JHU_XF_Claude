# Anking_JHU_XF_Claude

AnKing Step Deck notes tagged by JHU SOM lecture, published as the AnkiHub optional tag group `JHU_XF_Claude`.

Tags: `JHU_XF_Claude::<Year>::<Block>::<Course>::<NN_Lecture_Name>` (AnkiHub copies start with `AnkiHub_Optional::`).

## Get the tags

- **With AnkiHub (recommended):** subscribe to the [tag group](https://app.ankihub.net/deck_extensions/1002/details/), then sync Anki. You get updates automatically.
- **Without AnkiHub:** follow [SETUP_WITH_CLAUDE.md](SETUP_WITH_CLAUDE.md).

## Classes

| Class | Module | Folder | Lecture tags | Notes |
|---|---|---|---|---|
| M1 / OSFM / NSS | 1 (Neuroanatomy) | [M1/OSFM/NSS](M1/OSFM/NSS) | 26 | 503 |

Each module has two scripts: `*_anki_tags.py` (maintainer, AnkiHub layout) and `*_tags_no_ankihub.py` (everyone else).

## Layout

    <Year>/<Block>/<Course>/   scripts for one class
    skill/anking-lecture-tags/ Claude skill that makes new ones

## Adding a class or module

Use the skill in [skill/anking-lecture-tags](skill/anking-lecture-tags/SKILL.md). It covers getting lectures, AnkiHub Smart Search, building the scripts, publishing and verifying.

## Caveats

- Matches come from AnkiHub Smart Search and are not hand-reviewed.
- NSS Module 1: the brainstem / cranial nerves set (133 notes) is very broad; Synaptic Plasticity (1), Hippocampus/Amygdala (2) and Microglia (3) are probably incomplete; Clinical Reasoning had no matches; labs are not included.
- NSS Module 1 lectures 01, 02, 06, 13 and 18 were matched from text only (PDFs over the upload limit).
- No course materials are stored here.
