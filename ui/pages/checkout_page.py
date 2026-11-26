from playwright.sync_api import expect
from core.config import Config
from ui.base_element import BaseElement
from ui.pages.product_page import money
class CheckoutPage:
    FIELDS = {"first":"#billing_first_name", "last":"#billing_last_name", "address":"#billing_address_1", "phone":"#billing_phone", "email":"#billing_email"}
    PAYMENT = "#payment_method_cod"
    TERMS = "#terms"
    SUBMIT = "#place_order"
    TOTAL = "#order_review .order-total .woocommerce-Price-amount"
    def __init__(self, page): self.page = page
    def prepare(self, title, qty, total):
        for key, selector in self.FIELDS.items():
            BaseElement(self.page, selector, key).fill(getattr(Config, key))
        self.page.locator(self.PAYMENT).check()
        self.page.locator(self.TERMS).check()
        expect(self.page.locator("#order_review .cart_item")).to_have_count(1)
        expect(self.page.locator("#order_review .cart_item")).to_contain_text(title)
        expect(self.page.locator("#order_review .product-quantity")).to_contain_text(str(qty))
        expect(self.page.locator(self.SUBMIT)).to_be_enabled()
        assert money(self.page.locator(self.TOTAL).inner_text()) == total
    def submit(self):
        if not Config.allow_order: raise RuntimeError("Real order disabled")
        BaseElement(self.page, self.SUBMIT, "Confirm order").click()
    def verify_order(self, title, qty, total):
        expect(self.page.locator(".woocommerce-thankyou-order-received")).to_contain_text("Ваш заказ принят")
        number = self.page.locator(".woocommerce-order-overview__order strong").inner_text().strip()
        assert number.isdigit() and int(number) > 0
        row = self.page.locator(".woocommerce-table--order-details tbody tr")
        expect(row).to_have_count(1)
        expect(row).to_contain_text(title)
        expect(row.locator(".product-quantity")).to_contain_text(str(qty))
        assert money(row.locator(".product-total").inner_text()) == total
        assert money(self.page.locator(".woocommerce-order-overview__total strong").inner_text()) == total
