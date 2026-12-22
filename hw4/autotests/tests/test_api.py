import allure
import pytest

import api_client as api
import test_data as data

ORDER_FIELDS = ["id", "address", "items", "status", "totalAmount", "currency", "deliveryZone"]


def create_and_get_id():
    return api.create_order(data.VALID).json()["id"]


# Позитивные

@allure.feature("Создание и получение заказа")
def test_create_order_returns_201_and_shape():
    resp = api.create_order(data.VALID)
    assert resp.status_code == 201
    body = resp.json()
    for f in ORDER_FIELDS:
        assert f in body
    assert body["status"] == "CREATED"
    assert body["currency"] == "EUR"


@allure.feature("Создание и получение заказа")
def test_get_created_order():
    order_id = create_and_get_id()
    resp = api.get_order(order_id)
    assert resp.status_code == 200
    assert resp.json()["id"] == order_id


@allure.feature("Создание и получение заказа")
def test_total_amount_medium_x2_is_20():
    payload = {"address": data.VALID["address"],
               "items": [{"name": "Margherita", "size": "MEDIUM", "qty": 2}]}
    body = api.create_order(payload).json()
    assert float(body["totalAmount"]) == 20.0


@allure.feature("Создание и получение заказа")
def test_created_order_appears_in_list():
    order_id = create_and_get_id()
    ids = [o["id"] for o in api.list_orders().json()]
    assert order_id in ids


# Негативные

@allure.feature("Негативные сценарии")
@pytest.mark.parametrize("payload", [
    data.EMPTY_ITEMS,   # пустые позиции
    data.NO_ADDRESS,    # нет адреса
    data.BAD_SIZE,      # неверный размер
    data.ZERO_QTY,      # нулевое количество
])
def test_invalid_order_returns_400(payload):
    assert api.create_order(payload).status_code == 400


@allure.feature("Негативные сценарии")
def test_get_missing_order_returns_404():
    resp = api.get_order(data.MISSING_ID)
    assert resp.status_code == 404


@allure.feature("Негативные сценарии")
def test_get_bad_id_returns_400():
    assert api.get_order("not-a-uuid").status_code == 400


@allure.feature("Негативные сценарии")
def test_error_body_is_structured():
    body = api.get_order(data.MISSING_ID).json()
    for f in ["timestamp", "status", "error", "message", "path"]:
        assert f in body
    assert body["status"] == 404


# Статусы, отмена, удаление

@allure.feature("Статусы и жизненный цикл")
def test_status_chain_passes():
    order_id = create_and_get_id()
    for expected in data.STATUS_CHAIN:
        resp = api.change_status(order_id, expected)
        assert resp.status_code == 200
        assert resp.json()["status"] == expected


@allure.feature("Статусы и жизненный цикл")
def test_illegal_status_transition_returns_409():
    order_id = create_and_get_id()
    for status in data.STATUS_CHAIN:
        api.change_status(order_id, status)
    assert api.change_status(order_id, "PAID").status_code == 409


@allure.feature("Статусы и жизненный цикл")
def test_bad_status_returns_400():
    order_id = create_and_get_id()
    assert api.change_status(order_id, "NOT_A_STATUS").status_code == 400


@allure.feature("Статусы и жизненный цикл")
def test_cancel_order_returns_204_and_sets_cancelled():
    order_id = create_and_get_id()
    resp = api.cancel_order(order_id, "Ошибся при оформлении")
    assert resp.status_code == 204
    assert api.get_order(order_id).json()["status"] == "CANCELLED"


@allure.feature("Статусы и жизненный цикл")
def test_cancel_delivered_order_returns_409():
    order_id = create_and_get_id()
    for status in data.STATUS_CHAIN:
        api.change_status(order_id, status)
    assert api.cancel_order(order_id, "Поздно").status_code == 409


@allure.feature("Статусы и жизненный цикл")
def test_cancel_without_reason_returns_400():
    order_id = create_and_get_id()
    import requests
    resp = requests.delete(f"http://localhost:8080/orders/{order_id}")
    assert resp.status_code == 400


@allure.feature("Статусы и жизненный цикл")
def test_remove_order_returns_204_and_deletes():
    order_id = create_and_get_id()
    resp = api.remove_order(order_id, "Удалить насовсем")
    assert resp.status_code == 204
    assert api.get_order(order_id).status_code == 404


@allure.feature("Статусы и жизненный цикл")
def test_remove_missing_order_returns_404():
    assert api.remove_order(data.MISSING_ID, "Причина").status_code == 404