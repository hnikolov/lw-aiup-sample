"""Helpers shared by the test files: adding notes, reading them back, restoring a backup."""

import json


def add_notes(page, *texts):
    for text in texts:
        page.fill("#t", text)
        page.click("#add")


def notes_on_screen(page):
    return page.locator("#list li").all_inner_texts()


def stored_notes(page):
    return page.evaluate("JSON.parse(localStorage.getItem('notes_v1'))")


def backup_file(notes, **overrides):
    data = {"app": "quick-notes", "version": 1, "createdAt": "2026-12-18T09:30:00Z", "notes": notes, **overrides}
    return {"name": "backup.json", "mimeType": "application/json", "buffer": json.dumps(data).encode()}


def restore(page, payload, accept=True):
    """Pick a backup file, answer the confirmation, wait for the app's message.

    Returns the confirmation text, or None if the app showed none (e.g. it rejected the file).
    """
    seen = []

    def on_dialog(dialog):
        seen.append(dialog.message)
        dialog.accept() if accept else dialog.dismiss()

    page.evaluate("document.querySelector('#msg').textContent = ''")
    page.on("dialog", on_dialog)
    page.set_input_files("#file", payload)
    page.wait_for_function("document.querySelector('#msg').textContent !== ''")
    page.remove_listener("dialog", on_dialog)
    return seen[0] if seen else None
