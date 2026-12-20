# F04 Search

Users find notes in their note list by typing part of the text.

## Scope
- Search the notes by text; the list shows only the notes that contain it.
- Clear the search to see the whole note list again.
- Show how many notes match the search.
- Not here: the full note list, the note count without a search, the message when there are no notes yet → F01

## Acceptance criteria
- **F04.1** [auto] Typing search text shows only the notes that contain it, in note list order; the
  list updates with every change of the search text, without pressing a button.
- **F04.2** [auto] The search ignores upper and lower case: "milk" finds "Buy Milk" and "MILK", and
  "MILK" finds "milk".
- **F04.3** [auto] The search text is matched literally as plain text: "a.c" finds "a.c" but not "abc",
  and "<b>" finds a note containing `<b>`.
- **F04.4** [auto] Spaces at the start and end of the search text are ignored; a search that is empty or
  only spaces shows the whole note list.
- **F04.5** [auto] While a search is active, the count above the list shows matching notes of all notes:
  "0 of 7 notes", "2 of 7 notes", "1 of 1 note". Without a search the count is as in F01.8.
- **F04.6** [auto] (planned) Adding a note (F01.1) or a confirmed restore (F02.4) empties the search, so the whole
  note list is shown, including the new notes.
- **F04.7** [auto] (planned) When adding or restoring changes no notes (empty note F01.3, storage full F01.9 or
  F02.10, invalid file F02.5 or F02.6, cancelled restore F02.3), the search text and the shown notes stay as they
  were.
- **F04.8** [auto] After a reload the search is empty and the whole note list is shown.
