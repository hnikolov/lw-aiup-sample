import datetime
import json

from helpers import add_notes, backup_file, notes_on_screen, restore


def download_backup(page):
    with page.expect_download() as info:
        page.click("#backup")
    download = info.value
    return download.suggested_filename, json.loads(open(download.path(), encoding="utf-8").read())


def test_f02_1_backup_file_name_and_content(page):
    page.goto("/")
    add_notes(page, "first", "second", "third")
    local_date = page.evaluate(
        "(() => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`; })()"
    )
    name, data = download_backup(page)
    assert name == f"quick-notes-backup-{local_date}.json"
    assert data["app"] == "quick-notes"
    assert data["version"] == 1
    assert data["notes"] == ["first", "second", "third"]
    datetime.datetime.fromisoformat(data["createdAt"].replace("Z", "+00:00"))


def test_f02_2_backup_with_no_notes(page):
    page.goto("/")
    _, data = download_backup(page)
    assert data["notes"] == []


def test_f02_3_confirm_states_counts_and_cancel_keeps_notes(page):
    page.goto("/")
    add_notes(page, "a", "b")
    message = restore(page, backup_file(["x", "y", "z"]), accept=False)
    assert message == "Replace 2 notes with 3 notes from the backup?"
    assert notes_on_screen(page) == ["a", "b"]
    page.reload()
    assert notes_on_screen(page) == ["a", "b"]


def test_f02_4_restore_replaces_in_order_and_survives_reload(page):
    page.goto("/")
    add_notes(page, "old")
    restore(page, backup_file(["z", "a", "m"]))
    assert notes_on_screen(page) == ["z", "a", "m"]
    page.reload()
    assert notes_on_screen(page) == ["z", "a", "m"]


import pytest


def raw_file(text):
    return {"name": "backup.json", "mimeType": "application/json", "buffer": text.encode()}


@pytest.mark.parametrize("payload", [
    raw_file("this is not json"),
    raw_file(json.dumps({"app": "other-app", "version": 1, "notes": ["x"]})),
    raw_file(json.dumps({"app": "quick-notes", "version": 1})),
    raw_file(json.dumps({"app": "quick-notes", "version": 1, "notes": ["ok", ""]})),
    raw_file(json.dumps({"app": "quick-notes", "version": 1, "notes": ["ok", 42]})),
    raw_file(json.dumps({"app": "quick-notes", "version": 1, "notes": ["ok", "   "]})),
    raw_file(json.dumps({"app": "quick-notes", "version": 1, "notes": ["ok", " x "]})),
], ids=["not-json", "wrong-app", "no-notes", "empty-note", "number-note", "blank-note", "untrimmed-note"])
def test_f02_5_invalid_files_rejected(page, payload):
    page.goto("/")
    add_notes(page, "keep")
    assert restore(page, payload) is None
    message = page.locator("#msg").inner_text()
    assert "not a valid" in message and "not changed" in message
    page.reload()
    assert notes_on_screen(page) == ["keep"]


def test_f02_6_newer_version_rejected(page):
    page.goto("/")
    add_notes(page, "keep")
    assert restore(page, backup_file(["x"], version=2)) is None
    assert "newer version of the app" in page.locator("#msg").inner_text()
    page.reload()
    assert notes_on_screen(page) == ["keep"]


def test_f02_7_restore_over_unreadable_storage(page):
    page.goto("/")
    page.evaluate("localStorage.setItem('notes_v1', '{oops')")
    page.reload()
    message = restore(page, backup_file(["x", "y"]))
    assert message == "Replace the unreadable stored notes with 2 notes from the backup?"
    page.reload()
    assert notes_on_screen(page) == ["x", "y"]


def test_f02_10_storage_full_keeps_old_notes(page):
    page.goto("/")
    add_notes(page, "keep")
    page.evaluate("""() => {
        Storage.prototype.setItem = function () { throw new DOMException("full", "QuotaExceededError"); };
    }""")
    restore(page, backup_file(["x"]))
    assert "storage is full" in page.locator("#msg").inner_text()
    page.reload()
    assert notes_on_screen(page) == ["keep"]


def test_f02_8_backup_and_restore_offline(page, context):
    page.goto("/")
    add_notes(page, "a")
    context.set_offline(True)
    _, data = download_backup(page)
    assert data["notes"] == ["a"]
    restore(page, backup_file(["b", "c"]))
    assert notes_on_screen(page) == ["b", "c"]
