class MenuPage:
    @staticmethod
    def menu(name: str) -> str:
        return f"a.oxd-main-menu-item:has(span.oxd-main-menu-item--name:has-text('{name}'))"
