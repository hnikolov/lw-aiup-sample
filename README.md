# Quick Notes: an lw-aiup sample

A tiny notes app (one `index.html`, no build step, data in the browser) used to show
[lightweight AIUP (lw-aiup)](https://github.com/hnikolov/lw-aiup) in practice: a Claude Code plugin that keeps a permanent, tested record of what an
app does.

**[Try the app](https://hnikolov.github.io/lw-aiup-sample/)**: it runs in your browser, and your notes stay on your device.

The app is deliberately small. The interesting part is its **git history**: each commit is one step of the
process, so you can see what each step produces.

## Read the history

The app started as existing code without specs (tag `v0.9.0`) and was brought under lw-aiup in release `v1.0.0`.
Release `v1.1.0` then shows everyday work: a small change, a bug fix and a new feature.
Each step is explained in the [tutorial](https://hnikolov.github.io/lw-aiup/).

| Step | Commit | What you see |
|---|---|---|
| Existing app | `8418332` (`v0.9.0`) | The code before lw-aiup: no specs, two tests. |
| `/vision`, `/features` | `106c79c` | `docs/vision.md` drafted from the code, three feature areas. |
| `/reverse-engineer F01` | `f21cd03` | Criteria recovered from the code. A bug found on the way (notes could run as markup) became a criterion to fix: F01.7 `(planned)`. |
| `/spec F02` | `1b0aef8` | Backup & restore specified as `(planned)` criteria; the backup format in `docs/domain.md`. |
| `/impl-plan F02`, implement | `c925b40` … `0adc4eb` | One commit per phase: the injection bug fixed first (F01.7), then backup, restore, failure cases, offline. Spec, code and tests change together. |
| `/accept` | `6ff123c` | Missing tests for F01 added. |
| `/release 1.0.0` | `d0bced8` (`v1.0.0`) | `docs/release-notes.md`: what is new for users, and how it was verified. |
| [Small change](https://hnikolov.github.io/lw-aiup/examples/small-change.html) | `19d1b68` | Asked in plain words, no command: the note count, with its criterion F01.8 and test in one commit. |
| [Bug fix](https://hnikolov.github.io/lw-aiup/examples/bug-fix.html) | `625add1` | A user's report reproduced as a failing test, then fixed; new criterion F01.9. |
| [New feature](https://hnikolov.github.io/lw-aiup/examples/new-feature.html): `/features`, `/spec F04`, `/impl-plan F04`, `/accept F04` | `02f6d14` … `f67e5d6` | Search: a new area F04, eight criteria, built in three commits. |
| [`/release 1.1.0`](https://hnikolov.github.io/lw-aiup/examples/release.html) | `a3210f5` (`v1.1.0`) | Search and the note count under "New", the bug fix under "Fixed". |

Other commits are housekeeping: newer lw-aiup conventions, the README, `.gitignore`.

## Where to look

- `docs/features/` – what the app does, as acceptance criteria with IDs (`F02.3`).
- `docs/domain.md` – stored data and the backup file format.
- `tests/` – each test names the criteria it checks.
- `docs/release-notes.md` – per release: changes and verification.

## Run it

Use it online at https://hnikolov.github.io/lw-aiup-sample/, open `index.html` in a browser, or serve the folder:
`python -m http.server`.

Tests need Python:

```
python -m pip install -r tests/requirements-dev.txt
python -m playwright install chromium
python -m pytest
```

## Licence

MIT, see [LICENSE](LICENSE).
