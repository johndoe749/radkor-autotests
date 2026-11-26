from playwright.sync_api import expect
from core.config import Config
from urllib.parse import urlencode
class CatalogPage:
    PRODUCTS = "ul.products li.product"
    LINK = "a.woocommerce-LoopProduct-link"
    def __init__(self, page): self.page = page
    def search(self):
        # Standard WooCommerce search URL, pending live verification.
        self.page.goto(Config.base + "/?" + urlencode({"s": Config.query, "post_type": "product"}))
        expect(self.page.locator(self.PRODUCTS).first).to_be_visible()
    def open_product(self):
        item = self.page.locator(self.PRODUCTS).filter(has_text="Элемент крепежа шайба")
        expect(item).to_have_count(1)
        item.locator(self.LINK).click()
