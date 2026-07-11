from playwright.sync_api import Page


def test_calculator_addition(page: Page):
    page.goto("http://127.0.0.1:8000")

    page.fill("#a", "10")
    page.fill("#b", "5")

    page.click("#add")

    page.wait_for_timeout(500)

    assert "Result: 15" in page.locator("#result").inner_text()