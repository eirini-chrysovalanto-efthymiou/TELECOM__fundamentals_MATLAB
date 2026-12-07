-- Fictional customers and synthetic transactions; no personal or business data.
INSERT INTO customers VALUES
    (1, 'Alex', 'Ioannina'), (2, 'Dana', 'Athens'),
    (3, 'Niki', 'Thessaloniki'), (4, 'Sam', NULL), (5, 'Zoe', 'Patras');

INSERT INTO products VALUES
    (1, 'Notebook', 'Stationery', 350), (2, 'Pen', 'Stationery', 120),
    (3, 'Mug', 'Home', 800), (4, 'Bottle', 'Home', 1200),
    (5, 'Sticker', 'Accessories', 200);

INSERT INTO orders VALUES
    (1001, 1, '2026-01-03', 'paid'), (1002, 1, '2026-01-06', 'paid'),
    (1003, 3, '2026-02-02', 'paid'), (1004, 2, '2026-02-05', 'paid'),
    (1005, 3, '2026-02-08', 'paid'), (1006, 1, '2026-03-02', 'paid'),
    (1007, 2, '2026-03-05', 'paid'), (1008, 3, '2026-03-08', 'paid'),
    (1009, 4, '2026-03-10', 'paid'), (1010, 4, '2026-03-12', 'pending'),
    (1011, 1, '2026-03-13', 'cancelled');

-- Historical sale prices are kept here, independently of the current list price.
-- Order 1001 has two lines: COUNT(*) after the join is not an order count.
INSERT INTO order_items VALUES
    (1001, 1, 2, 350), (1001, 2, 5, 120),
    (1002, 3, 1, 800), (1003, 1, 3, 350),
    (1004, 4, 2, 1200), (1005, 2, 10, 120),
    (1006, 3, 2, 800), (1007, 1, 4, 350),
    (1008, 4, 1, 1200), (1009, 2, 4, 120),
    (1010, 1, 2, 350), (1011, 4, 1, 1200);
