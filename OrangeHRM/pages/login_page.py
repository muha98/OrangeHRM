from playwright.sync_api import Page, expect
from Locator.locator_login import locatorLogin
from .menu_page import MenuPage
from .base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    def navigate(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    def login(self, username: str, password: str):
        self.page.fill(locatorLogin.fieldUsername, username)
        self.page.fill(locatorLogin.fieldPassword, password)
        self.page.click(locatorLogin.btnLogin)
        # wait for sidebar "Admin" to be visible after successful login
        expect(self.page.locator(MenuPage.menu("Admin"))).to_be_visible()
