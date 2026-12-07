"""02 · Lists, tuples, dictionaries, sets and comprehensions."""


def count_products(products):
    counts = {}
    for product in products:
        name = product.strip().lower()
        if name:
            counts[name] = counts.get(name, 0) + 1
    return counts


def main():
    products = ["Notebook", "Pen", " notebook ", "Mug", "Pen"]
    counts = count_products(products)
    unique_names = sorted(set(name.strip().lower() for name in products))
    repeated = {name: count for name, count in counts.items() if count > 1}
    coordinates = (39.67, 20.85)  # A tuple keeps the latitude/longitude pair together.
    latitude, longitude = coordinates
    print("Counts:", counts)
    print("Unique names:", unique_names)
    print("Repeated products:", repeated)
    print("Tuple unpacking:", latitude, longitude)
    print("First two products:", products[:2])


if __name__ == "__main__":
    main()
