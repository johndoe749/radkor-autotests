import allure
from core.logger import log
class BaseElement:
    def __init__(self, page, selector, name):
        self.locator = page.locator(selector)
        self.name = name
    def click(self):
        with allure.step("Click: " + self.name):
            log.info("Click: %s", self.name)
            self.locator.click()
    def fill(self, value):
        with allure.step("Fill: " + self.name):
            log.info("Fill: %s = ********", self.name)
            self.locator.fill(value)
    def text(self):
        log.debug("Read: %s", self.name)
        return self.locator.inner_text()
