# Vision: Quick Notes

## Purpose
A personal quick-capture notes app: get a thought out of your head and into a list in a few seconds, and find it
there later.

## Users and context
One person, mostly on a phone, often with one hand and between other tasks; sometimes without a connection.
Notes stay on that device.

## Core journeys
- The user opens the app and captures a short text note in a few seconds.
- The user reviews the list of their notes, which survive closing the app and restarting the phone.
- The user backs up all notes to a file and restores them, e.g. after clearing browser data or on a new phone.

## Constraints
- **Stack:** HTML, CSS, vanilla JavaScript; no frameworks, no build step.
- **Data:** browser storage only; no backend.
- **Platform:** installable PWA that starts and works fully offline.

## Non-goals
- Accounts, sign-in or cloud sync.
- Rich text, images or attachments: notes are plain text.
- Folders, tags or categories: one flat list.
