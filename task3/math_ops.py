def double(x: float) -> float:
    """Повертає значення x, помножене на 2."""
    return x * 2


if __name__ == "__main__":
    raw_value = input("Введіть число: ")
    number = float(raw_value)
    print(f"Подвоєне значення: {double(number)}")