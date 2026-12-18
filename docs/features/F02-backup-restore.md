# F02 Backup & restore

Users save all their notes to a backup file and restore them from it, on the same or another device.

## Scope
- Back up all notes to a file.
- Restore notes from a backup file.
- Reject a file that is not a valid backup without touching existing notes.
- Not here: everyday storage of notes → F01

## Acceptance criteria
- **F02.1** [auto] (planned) Backup saves all notes, in list order, to a backup file named
  `quick-notes-backup-YYYY-MM-DD.json` (the device's local date).
- **F02.2** [auto] (planned) Backup is possible with zero notes; the file then contains an empty note list.
- **F02.3** [auto] (planned) Restore asks for confirmation, stating how many notes will be replaced by how many;
  cancelling changes nothing.
- **F02.4** [auto] (planned) After a confirmed restore the list shows exactly the backup's notes, in the backup's
  order, and they survive a reload.
- **F02.5** [auto] (planned) A file that is not a valid backup (not JSON, wrong format, a note that is not a
  non-empty text) is rejected with a message; existing notes stay unchanged.
- **F02.6** [auto] (planned) A backup file from a newer, unknown format version is rejected with a message saying
  it needs a newer version of the app; existing notes stay unchanged.
- **F02.7** [auto] (planned) Restore also works when the stored notes are unreadable (F01.6); the confirmation then
  says the unreadable data will be replaced.
- **F02.8** [auto] (planned) Backup and restore work without a connection.
- **F02.9** [manual] (planned) Backup on one phone can be restored on another.
  Steps: phone A: add 3 notes → Backup → send the file to phone B → phone B: install the app → Restore → pick the file.
  Expected: phone B lists the same 3 notes in the same order.
- **F02.10** [auto] (planned) If the restored notes cannot be saved (storage full), the user gets a message and the
  notes that were on the device before stay unchanged.
