import pytest
import allure
from playwright.sync_api import expect
from core.config import Config
from ui.pages.login_page import LoginPage
from testdata.auth_cases import CASES

def credentials():
    if not all((Config.email, Config.username, Config.password)):
        pytest.skip("Set EMAIL, USERNAME and PASSWORD in .env")

@pytest.mark.parametrize("case_id,kind,scenario,expected", CASES, ids=[c[0] for c in CASES])
def test_auth(page, case_id, kind, scenario, expected):
    credentials()
    allure.dynamic.title(case_id + " " + scenario + " " + kind)
    allure.dynamic.label("case_id", case_id)
    login = LoginPage(page)
    login.open()
    user = Config.email if kind == "email" else Config.username
    password = Config.password
    if scenario == "empty_user": user = ""
    elif scenario == "empty_password": password = ""
    elif scenario == "bad_format": user = "invalid@@example.invalid"
    elif scenario == "unknown": user = "radkor-test-nonexistent-92@example.invalid"
    elif scenario == "wrong_password": password = Config.password + "-incorrect"
    login.login(user, password)
    if expected == "success": login.assert_session()
    else: login.assert_rejected(expected)

@allure.title("TC-A-08 Password recovery link")
def test_recovery(page):
    login = LoginPage(page); login.open()
    page.locator(".woocommerce-LostPassword a").click()
    expect(page.locator("form.woocommerce-ResetPassword")).to_be_visible()

@allure.title("TC-A-09 Password masked")
def test_password_mask(page):
    login = LoginPage(page); login.open()
    login.password.fill("sample-not-a-secret")
    expect(login.password.locator).to_have_attribute("type", "password")

@allure.title("TC-A-12 Logout")
def test_logout(page):
    credentials()
    login = LoginPage(page); login.open(); login.login(Config.email, Config.password)
    login.assert_session(); login.logout()
    login.open()
    expect(page.locator(login.LOGOUT)).to_have_count(0)
