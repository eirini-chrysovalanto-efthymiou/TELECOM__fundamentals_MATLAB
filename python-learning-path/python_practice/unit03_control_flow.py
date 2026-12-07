"""03 · Conditions, for/while loops, continue and break."""


def stock_status(quantity):
    if quantity < 0:
        raise ValueError("Stock cannot be negative")
    if quantity == 0:
        return "out of stock"
    if quantity < 5:
        return "low stock"
    return "available"


def take_until_limit(prices, budget):
    """Take valid prices in order; stop at the first one over the budget."""
    if budget < 0:
        raise ValueError("Budget cannot be negative")
    selected = []
    total = 0
    for price in prices:
        if price < 0:
            continue  # Ignore invalid entries in this particular exercise.
        if total + price > budget:
            break
        selected.append(price)
        total += price
    return selected, total


def main():
    for quantity in [0, 3, 10]:
        print(quantity, "->", stock_status(quantity))
    print("Basket:", take_until_limit([3.5, -1, 1.2, 8, 2], 10))
    remaining = 3
    while remaining > 0:
        print("Countdown:", remaining)
        remaining -= 1


if __name__ == "__main__":
    main()
