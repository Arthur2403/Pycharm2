products: list[dict[str, object]] = [
    {"id": 1, "name": "Ноутбук", "price": 28500.0},
    {"id": 2, "name": "Миша бездротова", "price": 850.0},
    {"id": 3, "name": "Механічна клавіатура", "price": 2400.0},
]


def get_product(product_id: int) -> dict[str, object] | None:
    for product in products:
        if product["id"] == product_id:
            return product
    return None