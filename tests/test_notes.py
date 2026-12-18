def test_add_note(page):
    page.goto("/")
    page.fill("#t", "hello"); page.click("#add")
    assert page.locator("#list li").inner_text() == "hello"

def test_notes_survive_reload(page):
    page.goto("/")
    page.fill("#t", "x"); page.click("#add"); page.reload()
    assert page.locator("#list li").count() == 1
