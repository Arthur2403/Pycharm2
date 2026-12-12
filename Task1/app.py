import utilities
from utilities import calculate_vat, format_currency
import utilities as utils


def main() -> None:
    base_price = 602.50

    # 1. Імпорт всього модуля
    vat_full = utilities.calculate_vat(base_price)
    print(f"[import utilities] ПДВ: {utilities.format_currency(vat_full)}")

    # 2. Імпорт конкретних об'єктів
    vat_direct = calculate_vat(base_price)
    print(f"[from utilities import ...] ПДВ: {format_currency(vat_direct)}")

    # 3. Імпорт модуля під псевдонімом
    total_with_vat = base_price + utils.calculate_vat(base_price)
    print(f"[import utilities as utils] Разом з ПДВ: {utils.format_currency(total_with_vat)}")


if __name__ == "__main__":
    main()