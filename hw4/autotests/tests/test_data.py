VALID = {
    "address": {"city": "Dolgoprudniy", "street": "Pervomayskaya", "house": "32k2",
                "apartment": "312", "postcode": "101000"},
    "items": [{"name": "Pepperoni", "size": "LARGE", "qty": 1}],
}

EMPTY_ITEMS = {"address": VALID["address"], "items": []}

NO_ADDRESS = {"address": None, "items": VALID["items"]}

BAD_SIZE = {"address": VALID["address"],
            "items": [{"name": "Pepperoni", "size": "big", "qty": 1}]}

ZERO_QTY = {"address": VALID["address"],
            "items": [{"name": "Pepperoni", "size": "LARGE", "qty": 0}]}

# валидная цепочка переходов статусов
STATUS_CHAIN = ["PAID", "COOKING", "OUT_FOR_DELIVERY", "DELIVERED"]

MISSING_ID = "00000000-0000-0000-0000-000000000000"