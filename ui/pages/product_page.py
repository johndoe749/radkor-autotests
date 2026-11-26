import re
from decimal import Decimal
from playwright.sync_api import expect
from core.config import Config
from ui.base_element import BaseElement

def money(text):
    match = re.search(r"[0-9][0-9\s\u00a0]*(?:[,.][0-9]{1,2})?", text)
    assert match, "Price missing"
    return Decimal(re.sub(r"\s", "", match.group()).replace(",", "."))
class ProductPage:
    TITLE = "h1.product_title"
    SKU = ".product_meta .sku"
    PRICE = ".summary .price .woocommerce-Price-amount"
    QTY = "form.cart input.qty"
    ADD = "form.cart button.single_add_to_cart_button"
    def __init__(self, page): self.page = page
    def inspect(self):
        expect(self.page.locator(self.SKU)).to_have_text(Config.sku)
        title = self.page.locator(self.TITLE).inner_text()
        assert "шайба" in title.lower()
        price = money(self.page.locator(self.PRICE).inner_text())
        assert price > 0
        return title, price
    def add(self, quantity):
        BaseElement(self.page, self.QTY, "Quantity").fill(str(quantity))
        BaseElement(self.page, self.ADD, "Add to cart").click()
        expect(self.page.locator(".woocommerce-message")).to_be_visible()
