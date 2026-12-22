"""Страница Dynamic ID: кнопка с динамическим id."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class DynamicIdPage(BasePage):
    PATH = "/dynamicid"

    # id у кнопки динамический, поэтому ищем по тексту/классу, не по id
    BUTTON = (By.XPATH, "//button[contains(text(), 'Button with Dynamic ID')]")

    def open_page(self):
        self.open(self.PATH)
        return self

    def get_button_id(self):
        return self.find(self.BUTTON).get_attribute("id")

    def click_button(self):
        self.click(self.BUTTON)
