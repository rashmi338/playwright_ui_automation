from playwright.sync_api import sync_playwright


def test_elements():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://demo.playwright.dev/todomvc/")
        page.get_by_placeholder("What needs to be done?").fill("Learn Playwright")
        page.get_by_placeholder("What needs to be done?").press("Enter")
        page.get_by_placeholder("What needs to be done?").fill("Practice Locators")
        page.get_by_placeholder("What needs to be done?").press("Enter")

