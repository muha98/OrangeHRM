from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def assert_visible(self, locator: str, timeout: int = 5000):
        expect(self.page.locator(locator)).to_be_visible(timeout=timeout)

    def click(self, locator: str, timeout: int = 5000):
        self.assert_visible(locator, timeout)
        self.page.click(locator)