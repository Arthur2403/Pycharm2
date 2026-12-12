VAT_RATE: float = 0.20


def calculate_vat(price: float) -> float:
    """Повертає суму ПДВ для вказаної ціни."""
    return price * VAT_RATE


def format_currency(amount: float) -> str:
    """Форматує число як грошову суму (наприклад, '120.50 грн')."""
    return f"{amount:.2f} грн"
