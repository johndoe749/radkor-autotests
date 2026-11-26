from playwright.sync_api import expect
from core.config import Config
from ui.pages.product_page import money
class CartPage:
    ROW = "tr.woocommerce-cart-form__cart-item"
    REMOVE = "a.remove"
    QTY = "input.qty"
    UPDATE = "button[name=update_cart]"
    CHECKOUT = "a.checkout-button"
    def __init__(self, page): self.page = page
    def open(self): self.page.goto(Config.base + "/cart.html")
    def clear(self):
        self.open()
        for _ in range(30):
            rows = self.page.locator(self.ROW)
            count = rows.count()
            if not count: return
            rows.first.locator(self.REMOVE).click()
            expect(rows).to_have_count(count - 1)
        raise AssertionError("Cart not empty")
    def verify(self, title, price, qty):
        row = self.page.locator(self.ROW)
        expect(row).to_have_count(1)
        expect(row.locator(".product-name")).to_contain_text(title)
        expect(row.locator(self.QTY)).to_have_value(str(qty))
        assert money(row.locator(".product-price").inner_text()) == price
        assert money(row.locator(".product-subtotal").inner_text()) == price * qty
    def update(self, qty):
        self.page.locator(self.ROW).locator(self.QTY).fill(str(qty))
        self.page.locator(self.UPDATE).click()
        expect(self.page.locator(".woocommerce-message")).to_be_visible()
    def checkout(self): self.page.locator(self.CHECKOUT).click()
