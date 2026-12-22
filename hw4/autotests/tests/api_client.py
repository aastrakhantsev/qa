import requests

from config import BASE_URL


def create_order(data):
    return requests.post(f"{BASE_URL}/orders", json=data)


def get_order(order_id):
    return requests.get(f"{BASE_URL}/orders/{order_id}")


def list_orders():
    return requests.get(f"{BASE_URL}/orders")


def change_status(order_id, status):
    return requests.patch(f"{BASE_URL}/orders/{order_id}/status", json={"status": status})


def cancel_order(order_id, reason):
    return requests.delete(f"{BASE_URL}/orders/{order_id}", params={"reason": reason})


def remove_order(order_id, reason):
    return requests.delete(f"{BASE_URL}/orders/{order_id}/remove", params={"reason": reason})