from helpers import add_notes, notes_on_screen


def search(page, text):
    page.fill("#q", text)


def test_f04_1_shows_only_matching_notes_in_order(page):
    page.goto("/")
    add_notes(page, "buy milk", "call mum", "milk tea")
    search(page, "milk")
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
