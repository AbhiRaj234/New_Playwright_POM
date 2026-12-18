import re
from pages.login_page import LoginPage
from playwright.sync_api import Page, expect  # type: ignore[import-not-found]

class ForgotPasswordPage(LoginPage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username_field = page.locator('input[name="username"]')
        self.reset_button = page.get_by_role("button", name="Reset Password", exact=True)
        self.cancel_button = page.get_by_role("button", name="Cancel", exact=True)
        self.success_message = page.locator(".oxd-text.oxd-text--h6.oxd-topbar-header-breadcrumb-module")
        self.error_message = page.locator(".oxd-alert-content-text")

    def expect_loaded(self) -> None:
        expect(self.page).to_have_url(
            re.compile(r"/auth/requestPasswordResetCode")
        )

    def enter_username(self, username: str) -> None:
        self.username_field.fill(username)