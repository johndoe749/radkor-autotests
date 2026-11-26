import pytest
import allure
from core.config import Config
from ui.pages.login_page import LoginPage
from ui.pages.catalog_page import CatalogPage
from ui.pages.product_page import ProductPage
from ui.pages.cart_page import CartPage
from ui.pages.checkout_page import CheckoutPage

def flow(page, submit=False):
    if not all((Config.email, Config.username, Config.password, Config.first, Config.last, Config.address, Config.phone)):
        pytest.skip("Configure account and authorized checkout data in .env")
    login = LoginPage(page)
    cart = CartPage(page)
    with allure.step("Login and verify session"):
        login.open(); login.login(Config.email, Config.password); login.assert_session()
    try:
        with allure.step("Reset cart"):
            cart.clear()
        with allure.step("Search and inspect product TC-M-03/14/15"):
            catalog = CatalogPage(page); catalog.search(); catalog.open_product()
            product = ProductPage(page); title, price = product.inspect()
        with allure.step("Add and recalculate TC-M-16/18"):
            product.add(1); cart.open(); cart.verify(title, price, 1)
            cart.update(2); cart.verify(title, price, 2)
        with allure.step("Checkout TC-M-25"):
            cart.checkout(); checkout = CheckoutPage(page); checkout.prepare(title, 2, price * 2)
        if submit:
            with allure.step("Submit and verify order TC-M-26"):
                checkout.submit(); checkout.verify_order(title, 2, price * 2)
    except Exception:
        # Preserve failure page for screenshot; next run clears cart.
        raise
    else:
        if not submit: cart.clear()

@allure.title("E2E-01 Checkout preview (no order sent)")
def test_checkout_preview(page): flow(page)

@pytest.mark.real_order
@allure.title("E2E-02 Full order TC-M-26")
def test_full_order(page):
    if not Config.allow_order: pytest.skip("Real order not authorized")
    flow(page, submit=True)
