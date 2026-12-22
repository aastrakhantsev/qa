"""Тесты Class Attribute: поиск кнопки по классу, alert."""

from pages.class_attribute_page import ClassAttributePage


def test_primary_button_found_by_class(driver):
    """Кнопка находится по классу btn-primary (не по точному совпадению класса)."""
    page = ClassAttributePage(driver).open_page()
    page.click_primary_button()
    text = page.get_alert_text()
    assert text == "Primary button pressed", f"неверный текст alert: {text}"
    page.accept_alert()
