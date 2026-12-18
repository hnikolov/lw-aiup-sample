import datetime
import json


def add_notes(page, *texts):
    for text in texts:
        page.fill("#t", text)
        page.click("#add")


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
