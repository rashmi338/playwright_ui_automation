import pytest
from playwright.sync_api import sync_playwright
import allure

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page


        if hasattr(page, "screenshot"):
            allure.attach(
                page.screenshot(),
                name="Screenshot",
                attachment_type=allure.attachment_type.PNG
            )
        context.close()
        browser.close()
