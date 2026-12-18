def add_notes(page, *texts):
    for text in texts:
        page.fill("#t", text)
        page.click("#add")


def notes_on_screen(page):
    return page.locator("#list li").all_inner_texts()


def stored_notes(page):
    return page.evaluate("JSON.parse(localStorage.getItem('notes_v1'))")


def test_add_note(page):
    """F01.1"""
    page.goto("/")
    add_notes(page, "first", "second")
    assert notes_on_screen(page) == ["first", "second"]
    assert page.input_value("#t") == ""


def test_f01_2_spaces_trimmed_before_saving(page):
    page.goto("/")
    add_notes(page, "   padded note  ")
    assert notes_on_screen(page) == ["padded note"]
    assert stored_notes(page) == ["padded note"]


def test_f01_3_empty_or_blank_note_not_added(page):
    page.goto("/")
    add_notes(page, "keep")
    add_notes(page, "")
    add_notes(page, "    ")
    assert notes_on_screen(page) == ["keep"]
    assert stored_notes(page) == ["keep"]


def test_f01_4_notes_listed_oldest_first(page):
    page.goto("/")
    add_notes(page, "one", "two", "three")
    assert notes_on_screen(page) == ["one", "two", "three"]
    page.reload()
    assert notes_on_screen(page) == ["one", "two", "three"]


def test_notes_survive_reload(page):
    """F01.5"""
    page.goto("/")
    add_notes(page, "x", "y")
    page.reload()
    assert notes_on_screen(page) == ["x", "y"]


def test_f01_7_note_shown_as_plain_text(page):
    page.goto("/")
    texts = ["<b>x</b>", '<img src=x onerror="window.__x=1">']
    add_notes(page, *texts)
    assert notes_on_screen(page) == texts
    # No element was created from the text, so no markup or script from it can run.
    assert page.locator("#list li *").count() == 0
