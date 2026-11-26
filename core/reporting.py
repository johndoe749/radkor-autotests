import allure
from core.logger import log
from core.config import Config
import re

def redact(value):
    for secret in sorted(Config.secrets(), key=len, reverse=True):
        value = value.replace(secret, "********")
    value = re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", "[email]", value)
    return value

def screenshot(page):
    # Only public pages are safe for screenshots. On account/checkout pages
    # mask the entire body; never expose order details or arbitrary contacts.
    try:
        if page.is_closed():
            raise RuntimeError("page closed")
        masks = [page.locator("input, textarea, select, .woocommerce-error, .woocommerce-message, .woocommerce-info, .woocommerce-MyAccount-content, .woocommerce-order, .woocommerce-checkout, header, footer")]
        if any(x in page.url.lower() for x in ("account", "checkout", "order-received", "cart")):
            masks.append(page.locator("body"))
        for secret in Config.secrets():
            masks.append(page.get_by_text(secret, exact=False))
        allure.attach(page.screenshot(mask=masks, mask_color="#333333", timeout=5000), "Screenshot on failure (masked)", allure.attachment_type.PNG)
    except Exception:
        allure.attach("Screenshot unavailable: browser or masking failed", "Diagnostics", allure.attachment_type.TEXT)
        log.warning("Screenshot unavailable")
