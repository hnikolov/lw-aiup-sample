# F01 Notes

Users capture short plain-text notes and see all of them in one list that survives closing the app.

## Scope
- Add a note.
- List all notes in the order they were added.
- Show how many notes there are.
- Keep notes across reloads and restarts.
- Delete a note.
- Edit a note.
- Show a helpful message when there are no notes yet.
- Keep working when stored notes are corrupted or storage is full.
- Not here: saving notes to a file → F02
- Not here: finding notes by text → F04

## Acceptance criteria
- **F01.1** [auto] Adding a note shows it at the end of the list and empties the input field.
- **F01.2** [auto] Spaces at the start and end of a note are removed before it is saved.
- **F01.3** [auto] A note that is empty or only spaces is not added; nothing happens.
- **F01.4** [auto] Notes are listed in the order they were added, oldest first.
- **F01.5** [auto] Notes are still there after a reload.
- **F01.6** [auto] (planned) If the stored notes cannot be read, the app tells the user and keeps the unreadable data;
  adding a note does not overwrite it.
- **F01.7** [auto] Notes are shown exactly as typed, as plain text: `<b>x</b>` appears as those characters and
  never runs as markup.
- **F01.8** [auto] The number of notes is shown above the list and stays current after adding, reloading and
  restoring: "0 notes", "1 note", "2 notes", ….
- **F01.9** [auto] If a new note cannot be saved because storage is full, the user gets a message, the typed
  text stays in the input field and the stored notes are unchanged.
