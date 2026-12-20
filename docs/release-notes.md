# Release notes

## 1.1.0 (2026-12-21)

### New
- You can search your notes: type part of a note's text and the list shows only the notes that contain it, while
  you type. Upper and lower case do not matter, and the count shows how many notes match, e.g. "2 of 7 notes".
  After you add a note or restore a backup, the search is cleared so you see your whole note list. (F04)
- The number of notes is shown above the list. (F01.8)

### Fixed
- If your browser storage is full, adding a note now tells you so, and the text you typed stays in the input field instead of being lost. (F01.9)

### Known issues
- If the notes stored in the app become unreadable, the app does not tell you, and adding a note replaces them. Restoring a backup still works. (F01.6, planned)

### Verification
Automated (pytest + Playwright, Chromium, 2026-12-21): 25 pass, 0 fail.

| ID | Tag | Status | Criterion |
|---|---|---|---|
| F01.1 | auto | pass | Adding a note shows it at the end of the list and empties the input field. |
| F01.2 | auto | pass | Spaces at the start and end of a note are removed before it is saved. |
| F01.3 | auto | pass | A note that is empty or only spaces is not added; nothing happens. |
| F01.4 | auto | pass | Notes are listed in the order they were added, oldest first. |
| F01.5 | auto | pass | Notes are still there after a reload. |
| F01.6 | auto | planned | If the stored notes cannot be read, the app tells the user and keeps the unreadable data; adding a note does not overwrite it. |
| F01.7 | auto | pass | Notes are shown exactly as typed, as plain text: `<b>x</b>` appears as those characters and never runs as markup. |
| F01.8 | auto | pass | The number of notes is shown above the list and stays current after adding, reloading and restoring: "0 notes", "1 note", "2 notes", …. |
| F01.9 | auto | pass | If a new note cannot be saved because storage is full, the user gets a message, the typed text stays in the input field and the stored notes are unchanged. |
| F02.1 | auto | pass | Backup saves all notes, in list order, to a backup file named `quick-notes-backup-YYYY-MM-DD.json` (the device's local date). |
| F02.2 | auto | pass | Backup is possible with zero notes; the file then contains an empty note list. |
| F02.3 | auto | pass | Restore asks for confirmation, stating how many notes will be replaced by how many; cancelling changes nothing. |
| F02.4 | auto | pass | After a confirmed restore the list shows exactly the backup's notes, in the backup's order, and they survive a reload. |
| F02.5 | auto | pass | A file that is not a valid backup (not JSON, wrong format, a note that is not a non-empty text) is rejected with a message; existing notes stay unchanged. |
| F02.6 | auto | pass | A backup file from a newer, unknown format version is rejected with a message saying it needs a newer version of the app; existing notes stay unchanged. |
| F02.7 | auto | pass | Restore also works when the stored notes are unreadable (F01.6); the confirmation then says the unreadable data will be replaced. |
| F02.8 | auto | pass | Backup and restore work without a connection. |
| F02.9 | manual | planned | Backup on one phone can be restored on another. |
| F02.10 | auto | pass | If the restored notes cannot be saved (storage full), the user gets a message and the notes that were on the device before stay unchanged. |
| F04.1 | auto | pass | Typing search text shows only the notes that contain it, in note list order; the list updates with every change of the search text, without pressing a button. |
| F04.2 | auto | pass | The search ignores upper and lower case: "milk" finds "Buy Milk" and "MILK", and "MILK" finds "milk". |
| F04.3 | auto | pass | The search text is matched literally as plain text: "a.c" finds "a.c" but not "abc", and "<b>" finds a note containing `<b>`. |
| F04.4 | auto | pass | Spaces at the start and end of the search text are ignored; a search that is empty or only spaces shows the whole note list. |
| F04.5 | auto | pass | While a search is active, the count above the list shows matching notes of all notes: "0 of 7 notes", "2 of 7 notes", "1 of 1 note". Without a search the count is as in F01.8. |
| F04.6 | auto | pass | Adding a note (F01.1) or a confirmed restore (F02.4) empties the search, so the whole note list is shown, including the new notes. |
| F04.7 | auto | pass | When adding or restoring changes no notes (empty note F01.3, storage full F01.9 or F02.10, invalid file F02.5 or F02.6, cancelled restore F02.3), the search text and the shown notes stay as they were. |
| F04.8 | auto | pass | After a reload the search is empty and the whole note list is shown. |

- Agent checks: none defined.
- Manual checks: none due (F02.9, restore on another phone, is planned: it needs an installable app, F03).
- F04.8 (search empty after a reload) is verified in Chromium only; its test cannot tell whether other browsers
  refill the search field after a reload.
- Areas without criteria: F03 Install & offline (not built).

## 1.0.0 (2026-12-18)

First release with a specification. Compared with 0.9.0:

### New
- You can back up all your notes to a file and restore them later, on the same phone or another one. Restoring
  replaces your current notes only after you confirm, and works without a connection. (F02.1–F02.4, F02.8)
- Restoring is safe: a file that is not a Quick Notes backup, or that comes from a newer version of the app, is
  refused, and if your browser storage is full your current notes stay as they were. (F02.5, F02.6, F02.10)
- You can restore a backup even when the notes stored in the app have become unreadable. (F02.7)

### Fixed
- Notes are now always shown exactly as you typed them. Text that looks like web markup is no longer interpreted,
  so it can no longer change the page or run code. (F01.7)

### Known issues
- If the notes stored in the app become unreadable, the app does not tell you, and adding a note replaces them.
  Restoring a backup still works. (F01.6, planned)

### Verification
Automated (pytest + Playwright, 2026-12-18): 15 pass, 0 fail.

| ID | Tag | Status | Criterion |
|---|---|---|---|
| F01.1 | auto | pass | Adding a note shows it at the end of the list and empties the input field. |
| F01.2 | auto | pass | Spaces at the start and end of a note are removed before it is saved. |
| F01.3 | auto | pass | A note that is empty or only spaces is not added; nothing happens. |
| F01.4 | auto | pass | Notes are listed in the order they were added, oldest first. |
| F01.5 | auto | pass | Notes are still there after a reload. |
| F01.6 | auto | planned | If the stored notes cannot be read, the app tells the user and keeps the unreadable data; adding a note does not overwrite it. |
| F01.7 | auto | pass | Notes are shown exactly as typed, as plain text: `<b>x</b>` appears as those characters and never runs as markup. |
| F02.1 | auto | pass | Backup saves all notes, in list order, to a backup file named `quick-notes-backup-YYYY-MM-DD.json` (the device's local date). |
| F02.2 | auto | pass | Backup is possible with zero notes; the file then contains an empty note list. |
| F02.3 | auto | pass | Restore asks for confirmation, stating how many notes will be replaced by how many; cancelling changes nothing. |
| F02.4 | auto | pass | After a confirmed restore the list shows exactly the backup's notes, in the backup's order, and they survive a reload. |
| F02.5 | auto | pass | A file that is not a valid backup (not JSON, wrong format, a note that is not a non-empty text) is rejected with a message; existing notes stay unchanged. |
| F02.6 | auto | pass | A backup file from a newer, unknown format version is rejected with a message saying it needs a newer version of the app; existing notes stay unchanged. |
| F02.7 | auto | pass | Restore also works when the stored notes are unreadable (F01.6); the confirmation then says the unreadable data will be replaced. |
| F02.8 | auto | pass | Backup and restore work without a connection. |
| F02.9 | manual | planned | Backup on one phone can be restored on another. |
| F02.10 | auto | pass | If the restored notes cannot be saved (storage full), the user gets a message and the notes that were on the device before stay unchanged. |

- Agent checks: none defined.
- Manual checks: none due (F02.9, restore on another phone, is planned: it needs an installable app, F03).
- Areas without criteria: F03 Install & offline (not built).
