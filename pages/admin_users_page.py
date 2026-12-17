import re
from playwright.sync_api import Page, expect  # type: ignore[import-not-found]

class AdminUsersPage:
    def __init__(self, page: Page) -> None:
        self.page = page
    # this method returns a locator for a label element with the specified name
    def field_label(self, name: str):
        return self.page.locator("label").filter(
            #re.escape is used to escape any special characters in the name string, so that it can be used in a regular expression pattern
            has_text=re.compile(rf"^{re.escape(name)}$")
        )

    def open_add_user(self) -> None:
        self.page.get_by_role("button", name=re.compile(r"\bAdd$")).click()
        expect(self.page).to_have_url(re.compile(r"/admin/saveSystemUser"))
