# Domain

## Glossary
| Term | Meaning | Avoid |
|---|---|---|
| Note | A single piece of plain text the user captured. | item, entry, memo |
| Note list | All notes of the user, in the order they were added. | |
| Backup file | A file containing all notes, used to restore them. | export, dump |

## Storage
### `localStorage["notes_v1"]`
All notes, as a JSON array of strings in the order they were added (oldest first).
```json
["first note", "second note"]
```
- Missing key = no notes yet.
- Each string is non-empty and has no leading or trailing spaces.
- Unreadable content is never overwritten automatically (F01.6).

## Invariants
- A note is saved trimmed and never empty.
- Note text is always displayed as plain text, never interpreted as markup.
