from pages.login_page import LoginPage
from pages.menu_page import MenuPage
from pages.base_page import BasePage
from pages.admin_page import AdminPage
from playwright.sync_api import expect

def test_full_flow(page):
    login_page = LoginPage(page)
    base = BasePage(page)

    login_page.navigate()
    login_page.login("Admin", "admin123")

    base.click(MenuPage.menu("Admin"))
    base.click(AdminPage.menuAdmin("User Management "))
    base.click(AdminPage.subMenuAdmin("Users"))

    base.assert_visible(AdminPage.assertAdminPage("System Users"))