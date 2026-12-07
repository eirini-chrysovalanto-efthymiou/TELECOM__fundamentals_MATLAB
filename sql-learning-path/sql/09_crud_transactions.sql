-- Changes to the main tables are rolled back. COMMIT is shown on a temp table.
-- Run this file only against the synthetic practice database.

-- name: begin_practice_transaction
BEGIN;

-- name: insert_product
INSERT INTO products (product_id, product_name, category, list_price_cents)
VALUES (99, 'Practice folder', 'Stationery', 400);

-- name: read_inserted_product
SELECT product_id, product_name, list_price_cents FROM products WHERE product_id = 99;

-- name: update_product
UPDATE products SET list_price_cents = 450 WHERE product_id = 99;

-- name: read_updated_product
SELECT product_id, list_price_cents FROM products WHERE product_id = 99;

-- name: before_delete
SAVEPOINT before_delete;

-- name: delete_product
DELETE FROM products WHERE product_id = 99;

-- name: count_after_delete
SELECT COUNT(*) AS matching_products FROM products WHERE product_id = 99;

-- name: undo_delete
ROLLBACK TO before_delete;

-- name: read_restored_product
SELECT product_id, list_price_cents FROM products WHERE product_id = 99;

-- name: release_savepoint
RELEASE before_delete;

-- name: discard_practice_changes
ROLLBACK;

-- name: count_after_rollback
SELECT COUNT(*) AS matching_products FROM products WHERE product_id = 99;

-- name: create_temporary_notes
CREATE TEMPORARY TABLE practice_notes (note TEXT NOT NULL);

-- name: begin_commit_example
BEGIN;

-- name: insert_temporary_note
INSERT INTO practice_notes (note) VALUES ('COMMIT keeps this row in the current connection');

-- name: commit_temporary_note
COMMIT;

-- name: read_committed_note
SELECT note FROM practice_notes;

-- name: remove_temporary_notes
DROP TABLE practice_notes;
