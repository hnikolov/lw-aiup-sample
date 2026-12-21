from helpers import add_notes, backup_file, notes_on_screen, restore


def search(page, text):
    page.fill("#q", text)


def test_f04_1_shows_only_matching_notes_in_order(page):
    page.goto("/")
    add_notes(page, "buy milk", "call mum", "milk tea")
    # Type one character at a time: the list follows every change, no button pressed.
    box = page.locator("#q")
    box.press_sequentially("m")
    assert notes_on_screen(page) == ["buy milk", "call mum", "milk tea"]
    box.press_sequentially("i")
    assert notes_on_screen(page) == ["buy milk", "milk tea"]
    box.press_sequentially("lk t")
    assert notes_on_screen(page) == ["milk tea"]
    box.press("Backspace")
    box.press("Backspace")
    assert notes_on_screen(page) == ["buy milk", "milk tea"]
    search(page, "mum")
    assert notes_on_screen(page) == ["call mum"]


def test_f04_2_case_is_ignored(page):
    page.goto("/")
    add_notes(page, "Buy Milk", "MILK", "milk", "bread")
    search(page, "milk")
    assert notes_on_screen(page) == ["Buy Milk", "MILK", "milk"]
    search(page, "MILK")
    assert notes_on_screen(page) == ["Buy Milk", "MILK", "milk"]


def test_f04_3_literal_match(page):
    page.goto("/")
    add_notes(page, "a.c", "abc", "<b>x</b>", "f(x)", "fx", "2*3", "23")
    search(page, "a.c")
    assert notes_on_screen(page) == ["a.c"]
    search(page, "<b>")
    assert notes_on_screen(page) == ["<b>x</b>"]
    search(page, "(")
    assert notes_on_screen(page) == ["f(x)"]
    search(page, "*")
    assert notes_on_screen(page) == ["2*3"]


def test_f04_4_blank_search_shows_all_and_spaces_ignored(page):
    page.goto("/")
    add_notes(page, "buy milk", "call mum")
    search(page, "  milk  ")
    assert notes_on_screen(page) == ["buy milk"]
    search(page, "   ")
    assert notes_on_screen(page) == ["buy milk", "call mum"]
    search(page, "milk")
    search(page, "")
    assert notes_on_screen(page) == ["buy milk", "call mum"]


def test_f04_5_count_while_searching(page):
    page.goto("/")
    count = page.locator("#count")
    add_notes(page, "milk")
    search(page, "milk")
    assert count.inner_text() == "1 of 1 note"
    search(page, "")
    add_notes(page, "buy milk", "a", "b", "c", "d", "e")
    search(page, "milk")
    assert count.inner_text() == "2 of 7 notes"
    search(page, "nothing")
    assert count.inner_text() == "0 of 7 notes"
    search(page, "")
    assert count.inner_text() == "7 notes"


def test_f04_8_search_empty_after_reload(page):
    page.goto("/")
    add_notes(page, "buy milk", "call mum")
    search(page, "milk")
    page.reload()
    assert page.input_value("#q") == ""
    assert notes_on_screen(page) == ["buy milk", "call mum"]


def test_f04_6_add_and_restore_clear_search(page):
    page.goto("/")
    add_notes(page, "buy milk", "call mum")
    search(page, "milk")
    add_notes(page, "eggs")
    assert page.input_value("#q") == ""
    assert notes_on_screen(page) == ["buy milk", "call mum", "eggs"]
    search(page, "milk")
    restore(page, backup_file(["x", "y"]))
    assert page.input_value("#q") == ""
    assert notes_on_screen(page) == ["x", "y"]


def test_f04_7_search_kept_when_nothing_changes(page):
    page.goto("/")
    add_notes(page, "buy milk", "call mum")
    search(page, "milk")

    def assert_search_kept():
        assert page.input_value("#q") == "milk"
        assert notes_on_screen(page) == ["buy milk"]

    add_notes(page, "   ")  # F01.3
    assert_search_kept()
    newer = backup_file(["x"], version=2)
    invalid = {"name": "backup.json", "mimeType": "application/json", "buffer": b"not json"}
    for payload in [invalid, newer]:  # F02.5, F02.6
        restore(page, payload)
        assert_search_kept()
    restore(page, backup_file(["x"]), accept=False)  # F02.3
    assert_search_kept()

    page.evaluate("""() => {
        Storage.prototype.setItem = function () { throw new DOMException("full", "QuotaExceededError"); };
    }""")
    restore(page, backup_file(["x"]))  # F02.10
    assert "storage is full" in page.locator("#msg").inner_text()
    assert_search_kept()
    page.evaluate("document.querySelector('#msg').textContent = ''")
    add_notes(page, "new note")  # F01.9
    page.wait_for_selector("#msg:has-text('storage is full')")
    assert_search_kept()
