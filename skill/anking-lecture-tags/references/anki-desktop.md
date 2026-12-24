# Anki desktop (macOS)

Use computer use. Background tools work for menus and clicks; the debug console shortcut needs full-screen control, so tell the user why when requesting it. Release it as soon as that step is done. If the user is using the mouse, switch back to background tools.

The add-on sends, for each selected note, all of that note's group tags as they are locally. Assume the server replaces what it had with that list: a stale local copy could erase earlier modules' tags.

1. Sync. In Browse, count notes tagged `AnkiHub_Optional::JHU_XF_Claude` and compare with the website total (step 9). Stop if they differ.
2. File > Create Backup.
3. Copy or clone the script into a connected folder on their computer.
4. Cmd+Shift+; opens the debug console. Run `exec(open('<full path>').read())`, then Cmd+Return. It must end in `TAGGED`; `NOTHING CHANGED` means notes are missing, so find out why.
5. Close the console (Don't Save). Select **only this run's notes**: search `nid:<all IDs from this run, comma separated>` in Browse, Notes mode, click a row, Cmd+A.
6. If any of them already carried group tags, submit one such note first and confirm on the website that its old tags survived.
7. Right-click > Suggest Optional Tags. **Every tag group starts selected. Click `JHU_XF_Claude` so only it is highlighted**, and confirm by screenshot. The others belong to other people.
8. Check the "Submit without review" box state (it shows only for groups the user maintains), then Submit. If the dialog is on another Space, bring it to the current one and re-screenshot first.
9. Sync. At https://app.ankihub.net/deck_extensions/1002/details/ check the new paths and that earlier modules remain. 10 notes per page: (pages - 1) x 10 + rows on the last page = unique notes. Record the total for next time.

Removing tags: a note left with no group tag cannot be found by the group tag, and removal through submission is unreliable. Select by `nid:`, test on one note, and check the website. Subscribers may need to reset the tag group.

Undo: delete the tag in Browse's sidebar. Restoring an Anki backup does not undo an AnkiHub submission.
