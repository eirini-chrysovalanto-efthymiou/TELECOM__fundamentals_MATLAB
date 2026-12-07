PRAGMA foreign_keys = ON;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL CHECK(length(trim(customer_name)) > 0),
    city TEXT
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL UNIQUE,
    category TEXT NOT NULL,
    list_price_cents INTEGER NOT NULL CHECK(list_price_cents >= 0 AND typeof(list_price_cents) = 'integer')
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    order_date TEXT NOT NULL CHECK(order_date GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),
    status TEXT NOT NULL CHECK(status IN ('paid', 'pending', 'cancelled'))
);

CREATE TABLE order_items (
    order_id INTEGER NOT NULL REFERENCES orders(order_id),
    product_id INTEGER NOT NULL REFERENCES products(product_id),
    quantity INTEGER NOT NULL CHECK(quantity > 0 AND typeof(quantity) = 'integer'),
    unit_price_cents INTEGER NOT NULL CHECK(unit_price_cents >= 0 AND typeof(unit_price_cents) = 'integer'),
    PRIMARY KEY (order_id, product_id)
);

CREATE INDEX orders_customer_date ON orders(customer_id, order_date);
CREATE INDEX order_items_product ON order_items(product_id);
