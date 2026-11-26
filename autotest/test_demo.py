import pytest
import allure
from core.config import Config
from playwright.sync_api import expect
@pytest.mark.demo
@allure.title("DEMO-01 Intentional failure for screenshot")
def test_demo(page):
    page.goto(Config.base)
    expect(page.locator("#intentional-demo-nonexistent-element")).to_be_visible(timeout=2000)
