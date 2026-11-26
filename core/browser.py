from playwright.sync_api import sync_playwright
from core.config import Config
from core.logger import log
from contextlib import contextmanager
@contextmanager
def browser_page():
    with sync_playwright() as pw:
        browser = getattr(pw, Config.browser).launch(headless=Config.headless, slow_mo=Config.slow)
        context = browser.new_context(viewport={"width": 1440, "height": 900}, locale="ru-RU")
        page = context.new_page()
        page.set_default_timeout(Config.timeout)
        log.info("Browser started; headless=%s", Config.headless)
        try:
            yield page
        finally:
            context.close()
            browser.close()
