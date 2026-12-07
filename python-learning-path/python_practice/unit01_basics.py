"""01 · Variables, numeric types, strings and formatted output."""


def item_total(unit_price, quantity):
    if unit_price < 0 or quantity < 0:
        raise ValueError("Price and quantity cannot be negative")
    return unit_price * quantity


def main():
    product = "  Notebook  "
    unit_price = 3.50
    quantity = 2
    available = True
    name = product.strip().lower()
    total = item_total(unit_price, quantity)
    print(f"Product: {name.title()} | available: {available}")
    print(f"{quantity} × {unit_price:.2f} EUR = {total:.2f} EUR")
    print("String slicing:", name[:4], "| uppercase:", name.upper())
    print("Parsed quantity:", int("2"), "| parsed price:", float("3.50"))


if __name__ == "__main__":
    main()
