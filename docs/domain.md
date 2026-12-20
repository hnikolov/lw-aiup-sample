# Domain

## Glossary
| Term | Meaning | Avoid |
|---|---|---|
| Note | A single piece of plain text the user captured. | item, entry, memo |
| Note list | All notes of the user, in the order they were added. | |
| Backup file | A file containing all notes, used to restore them. | export, dump |
| Restore | Replacing all notes on the device with the notes of a backup file. | import, load |
| Search text | Text the user types to show only the notes that contain it, ignoring upper and lower case. Never stored. | filter, query |

## Storage
### `localStorage["notes_v1"]`
All notes, as a JSON array of strings in the order they were added (oldest first).
```json
["first note", "second note"]
```
- Missing key = no notes yet.
- Each string is non-empty and has no leading or trailing spaces.
- Unreadable content is never overwritten automatically (F01.6).

## File formats
### Backup file `quick-notes-backup-YYYY-MM-DD.json`
```json
{ "app": "quick-notes", "version": 1, "createdAt": "2026-12-18T09:30:00Z", "notes": ["first note", "second note"] }
```
- `app` must be `"quick-notes"`; `version` is an integer, currently `1`; `notes` follows the rules of `notes_v1`.
- A file with a higher `version` than the app knows is rejected, never partially read.

## Invariants
- A note is saved trimmed and never empty.
- Note text is always displayed as plain text, never interpreted as markup.
