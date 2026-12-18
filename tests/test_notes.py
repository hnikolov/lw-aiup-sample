def test_add_note(page):
    """F01.1"""
    page.goto("/")
    page.fill("#t", "hello"); page.click("#add")
    assert page.locator("#list li").inner_text() == "hello"

def test_notes_survive_reload(page):
    """F01.5"""
    page.goto("/")
    page.fill("#t", "x"); page.click("#add"); page.reload()
    assert page.locator("#list li").count() == 1

def test_f01_7_note_shown_as_plain_text(page):
    page.goto("/")
    for text in ["<b>x</b>", '<img src=x onerror="window.__x=1">']:
        page.fill("#t", text); page.click("#add")
    items = page.locator("#list li")
    assert items.all_inner_texts() == ["<b>x</b>", '<img src=x onerror="window.__x=1">']
    assert page.locator("#list b, #list img").count() == 0
    page.wait_for_timeout(200)
    assert page.evaluate("window.__x") is None
