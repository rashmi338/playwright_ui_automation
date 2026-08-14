from playwright.sync_api import sync_playwright, expect

from pages.login import LoginPage

import pytest

def test_successfull_login(page):
    page.goto("https://the-internet.herokuapp.com/login", wait_until="domcontentloaded")
    loginpage = LoginPage(page)
    loginpage.login("tomsmith", "SuperSecretPassword!")
    expect(loginpage.get_flash_message()).to_contain_text("You logged into a secure area!")

@pytest.mark.parametrize(
        "username, password, expected_message",
        [
            ("tomsmith", "WrongPassword!", "Your password is invalid!"),
            ("tomsmith", "123456","Your password is invalid!"),
            ("tomsmith", "password", "Your password is invalid!"),
            ("tomsmith", "Playwright123", "Your password is invalid!"),
        ]
    )

def test_invalid_login(page, username, password, expected_message):
    page.goto("https://the-internet.herokuapp.com/login", wait_until="domcontentloaded")
    loginpage = LoginPage(page)
    loginpage.login(username, password)
    expect(loginpage.get_flash_message()).to_contain_text(expected_message)