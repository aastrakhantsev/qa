# Тесты Dynamic ID

from pages.dynamic_id_page import DynamicIdPage


def test_button_clickable_by_text_not_id(driver):
    """Кнопка кликается по тексту/классу, несмотря на динамический id."""
    page = DynamicIdPage(driver).open_page()
    page.click_button()
    # если клик прошёл и страница жива — тест прошёл
    assert driver.current_url.endswith("/dynamicid")


def test_button_id_is_dynamic(driver):
    """При перезагрузке страницы id кнопки меняется."""
    page = DynamicIdPage(driver).open_page()
    first = page.get_button_id()
    page.open_page()  # перезагружаем
    second = page.get_button_id()
    assert first != second, f"id не изменился: {first}"
