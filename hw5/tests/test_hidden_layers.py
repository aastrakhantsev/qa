# Тесты Hidden Layers - зелёную кнопку нельзя кликнуть дважды

from pages.hidden_layers_page import HiddenLayersPage


def test_green_button_adds_layer_and_cannot_be_clicked_twice(driver):
    """После первого клика появляется новый слой, зелёная кнопка перекрыта."""
    page = HiddenLayersPage(driver).open_page()
    page.click_green_button()

    # после клика появляется синяя кнопка (новый слой поверх)
    assert page.blue_button_exists(), "синяя кнопка не появилась после клика"

    # зелёная кнопка больше не кликабельна — перекрыта слоем
    assert not page.green_button_is_clickable(), "зелёная кнопка кликабельна, но не должна быть"


def test_second_click_on_green_button_does_not_create_extra_layer(driver):
    """Повторный клик по перекрытой зелёной кнопке не добавляет лишний слой."""
    page = HiddenLayersPage(driver).open_page()
    page.click_green_button()

    # пробуем кликнуть зелёную ещё раз (она перекрыта)
    page.click_green_button_raw()

    # новых синих кнопок не должно появиться (их по-прежнему одна)
    blue_buttons = driver.find_elements(*HiddenLayersPage.BLUE_BUTTON)
    assert len(blue_buttons) == 1, f"появилось {len(blue_buttons)} синих кнопок вместо одной"
