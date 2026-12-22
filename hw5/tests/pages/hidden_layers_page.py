"""Страница Hidden Layers: зелёная кнопка накрывается новым слоем после клика."""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

from pages.base_page import BasePage


class HiddenLayersPage(BasePage):
    PATH = "/hiddenlayers"

    GREEN_BUTTON = (By.ID, "greenButton")
    BLUE_BUTTON = (By.ID, "blueButton")

    def open_page(self):
        self.open(self.PATH)
        return self

    def click_green_button(self):
        self.click(self.GREEN_BUTTON)

    def blue_button_exists(self):
        # возвращает True, если синяя кнопка появилась в DOM
        return len(self.driver.find_elements(*self.BLUE_BUTTON)) > 0

    def green_button_is_clickable(self):
        """Проверяет, что зелёная кнопка реально кликабельна (не перекрыта слоем).

        element_to_be_clickable не учитывает перекрытие слоями, поэтому делаем
        реальный клик и ловим ElementClickInterceptedException — Selenium бросает
        её именно когда элемент перекрыт другим элементом.
        """
        from selenium.common.exceptions import ElementClickInterceptedException
        try:
            self.driver.find_element(*self.GREEN_BUTTON).click()
            return True
        except ElementClickInterceptedException:
            return False

    def click_green_button_raw(self):
        """Клик без ожидания кликабельности — чтобы поймать перекрытие слоем."""
        ActionChains(self.driver).move_to_element(
            self.driver.find_element(*self.GREEN_BUTTON)).click().perform()