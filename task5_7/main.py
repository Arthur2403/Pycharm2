import shop
from shop import format_customer_info, get_product


def main() -> None:
    print(f"Версія пакета shop: {shop.__version__}")
    product = get_product(2)
    customer_info = format_customer_info("Олена Коваль", "olena@example.com")

    print("Товар:", product)
    print(customer_info)


if __name__ == "__main__":
    main()