from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.login_button = page.get_by_role("button", name= "Login")
        self.flash_message = page.locator("#flash")

    def login(self, username, password):
            self.username.fill(username)
            self.password.fill(password)
            self.login_button.click()

    def get_flash_message(self):
        return self.flash_message