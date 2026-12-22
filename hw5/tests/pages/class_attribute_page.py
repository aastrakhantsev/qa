"""Страница Class Attribute: кнопки с несколькими классами, alert."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ClassAttributePage(BasePage):
    PATH = "/classattr"

    # кнопка с классом btn-primary (правильный xpath по классу)
    PRIMARY_BUTTON = (By.XPATH, "//button[contains(@class, 'btn-primary')]")

    def open_page(self):
        self.open(self.PATH)
        return self

    def click_primary_button(self):
        self.click(self.PRIMARY_BUTTON)

    def get_alert_text(self):
        alert = self.wait.until(lambda d: d.switch_to.alert)
        return alert.text

    def accept_alert(self):
        self.driver.switch_to.alert.accept()
