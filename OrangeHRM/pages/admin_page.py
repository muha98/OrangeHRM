class AdminPage:
    @staticmethod
    def menuAdmin(name: str) -> str:
        return f"span.oxd-topbar-body-nav-tab-item:has-text('{name}')"

    @staticmethod
    def subMenuAdmin(name: str) -> str:
        return f"a.oxd-topbar-body-nav-tab-link:has-text('{name}')"

    @staticmethod
    def assertAdminPage(name: str) -> str:
        return f"h5.oxd-text.oxd-text--h5.oxd-table-filter-title:has-text('{name}')"