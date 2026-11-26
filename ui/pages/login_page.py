
import re

from playwright.sync_api import expect
from core.config import Config
from ui.base_element import BaseElement


class LoginPage:
    USER = "form.woocommerce-form-login #username"
    PASSWORD = "form.woocommerce-form-login #password"
    SUBMIT = "form.woocommerce-form-login button[name=login]"
    ERROR = ".woocommerce-error"
    ACCOUNT = ".woocommerce-MyAccount-content"
    LOGOUT = ".woocommerce-MyAccount-navigation-link--customer-logout a"
    GREETING = ".woocommerce-MyAccount-content p:first-of-type strong:first-of-type"

    def __init__(self, page):
        self.page = page
        self.user = BaseElement(page, self.USER, "Login identifier")
        self.password = BaseElement(page, self.PASSWORD, "Password")
        self.submit = BaseElement(page, self.SUBMIT, "Login")

    def open(self):
        self.page.goto(Config.base + Config.account)
        expect(self.user.locator).to_be_visible()

    def login(self, user, password):
        self.user.fill(user)
        self.password.fill(password)
        self.submit.click()

    def assert_session(self):
        logout = self.page.locator(self.LOGOUT)
        account = self.page.locator(self.ACCOUNT)
        greeting = self.page.locator(self.GREETING)

        expect(logout).to_be_visible()
        expect(account).to_be_visible()
        expect(greeting).to_be_visible()

        expected_username = (Config.username or "").strip()
        actual_username = greeting.inner_text().strip()

        assert expected_username, "USERNAME is not configured"

        assert (
            actual_username.casefold() == expected_username.casefold()
        ), "Wrong account: username mismatch"

        expect(self.user.locator).to_have_count(0)

    def assert_rejected(self, pattern):
        expect(self.user.locator).to_be_visible()
        expect(self.page.locator(self.LOGOUT)).to_have_count(0)

        error = self.page.locator(self.ERROR)
        invalid = self.page.locator(
            "form.woocommerce-form-login :invalid"
        )

        if invalid.count():
            assert invalid.count() > 0
        else:
            expect(error).to_be_visible()
            assert re.search(
                pattern, error.inner_text(), re.I
            ), "Unexpected login error"

    def logout(self):
        self.page.locator(self.LOGOUT).click()
        expect(self.user.locator).to_be_visible()
