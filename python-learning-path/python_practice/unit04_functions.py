"""04 · Arguments, return values, scope, reusable functions and docstrings."""

import math
from statistics import mean, median


def describe_values(values, *, digits=2):
    """Summarise finite numeric values; require at least one observation."""
    data = [float(value) for value in values]
    if not data or not all(math.isfinite(value) for value in data):
        raise ValueError("Supply at least one value, with no NaN or infinity")
    return {
        "count": len(data),
        "minimum": min(data),
        "maximum": max(data),
        "mean": round(mean(data), digits),
        "median": round(median(data), digits),
    }


def discounted_price(price, discount_pct=0):
    """Return a price after a percentage discount, before display rounding."""
    if not math.isfinite(price) or price < 0 or not 0 <= discount_pct <= 100:
        raise ValueError("Use a finite nonnegative price and a discount from 0 to 100")
    return price * (1 - discount_pct / 100)


def main():
    prices = [3.5, 1.2, 8, 12]
    print("Price summary:", describe_values(prices))
    print(f"20% discount on 12 EUR: {discounted_price(12, 20):.2f} EUR")
    print("Keyword argument:", describe_values(prices, digits=3))


if __name__ == "__main__":
    main()
