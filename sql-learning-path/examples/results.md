# Πλήρη αποτελέσματα SQL

Παράγονται με πραγματική εκτέλεση των 10 κεφαλαίων πάνω στα συνθετικά δεδομένα. Τα ποσά με κατάληξη `_cents` είναι ακέραια λεπτά του ευρώ, εκτός από τον μέσο όρο που μπορεί να έχει δεκαδικά.

## Ενότητα 01

### product_catalogue

| product_id | product_name | category | price_eur |
| --- | --- | --- | --- |
| 1 | Notebook | Stationery | 3.5 |
| 2 | Pen | Stationery | 1.2 |
| 3 | Mug | Home | 8.0 |
| 4 | Bottle | Home | 12.0 |
| 5 | Sticker | Accessories | 2.0 |

### distinct_categories

| category |
| --- |
| Accessories |
| Home |
| Stationery |

### latest_paid_orders

| order_id | order_date | customer_id |
| --- | --- | --- |
| 1009 | 2026-03-10 | 4 |
| 1008 | 2026-03-08 | 3 |
| 1007 | 2026-03-05 | 2 |

## Ενότητα 02

### affordable_stationery

| product_name | list_price_cents |
| --- | --- |
| Pen | 120 |
| Notebook | 350 |

### selected_cities

| customer_name | city |
| --- | --- |
| Alex | Ioannina |
| Dana | Athens |
| Sam | NULL |

### names_starting_with_n

| product_name |
| --- |
| Notebook |

### february_paid_orders

| order_id | order_date |
| --- | --- |
| 1003 | 2026-02-02 |
| 1004 | 2026-02-05 |
| 1005 | 2026-02-08 |

## Ενότητα 03

### text_and_nulls

| customer_id | name_upper | city_label | name_length |
| --- | --- | --- | --- |
| 1 | ALEX | Ioannina | 4 |
| 2 | DANA | Athens | 4 |
| 3 | NIKI | Thessaloniki | 4 |
| 4 | SAM | Unknown | 3 |
| 5 | ZOE | Patras | 3 |

### price_labels

| product_name | price_eur | price_band |
| --- | --- | --- |
| Notebook | 3.5 | under 5 EUR |
| Pen | 1.2 | under 5 EUR |
| Mug | 8.0 | 5 EUR or more |
| Bottle | 12.0 | 5 EUR or more |
| Sticker | 2.0 | under 5 EUR |

### order_months

| order_id | order_month | status_initial |
| --- | --- | --- |
| 1001 | 2026-01 | p |
| 1002 | 2026-01 | p |
| 1003 | 2026-02 | p |
| 1004 | 2026-02 | p |
| 1005 | 2026-02 | p |
| 1006 | 2026-03 | p |
| 1007 | 2026-03 | p |
| 1008 | 2026-03 | p |
| 1009 | 2026-03 | p |
| 1010 | 2026-03 | p |
| 1011 | 2026-03 | c |

## Ενότητα 04

### orders_by_status

| status | order_count |
| --- | --- |
| cancelled | 1 |
| paid | 9 |
| pending | 1 |

### paid_order_statistics

| paid_orders | item_lines | units | revenue_cents |
| --- | --- | --- | --- |
| 9 | 10 | 34 | 11430 |

### repeat_customers

| customer_id | paid_orders |
| --- | --- |
| 1 | 3 |
| 2 | 2 |
| 3 | 3 |

### null_count_difference

| customer_rows | known_cities |
| --- | --- |
| 5 | 4 |

## Ενότητα 05

### paid_order_details

| order_id | customer_name | product_name | quantity | line_revenue_cents |
| --- | --- | --- | --- | --- |
| 1001 | Alex | Notebook | 2 | 700 |
| 1001 | Alex | Pen | 5 | 600 |
| 1002 | Alex | Mug | 1 | 800 |
| 1003 | Niki | Notebook | 3 | 1050 |
| 1004 | Dana | Bottle | 2 | 2400 |
| 1005 | Niki | Pen | 10 | 1200 |
| 1006 | Alex | Mug | 2 | 1600 |
| 1007 | Dana | Notebook | 4 | 1400 |
| 1008 | Niki | Bottle | 1 | 1200 |
| 1009 | Sam | Pen | 4 | 480 |

### customers_including_zero_orders

| customer_id | customer_name | paid_orders |
| --- | --- | --- |
| 1 | Alex | 3 |
| 2 | Dana | 2 |
| 3 | Niki | 3 |
| 4 | Sam | 1 |
| 5 | Zoe | 0 |

### products_never_ordered

| product_id | product_name |
| --- | --- |
| 5 | Sticker |

## Ενότητα 06

### above_average_list_price

| product_name | list_price_cents |
| --- | --- |
| Mug | 800 |
| Bottle | 1200 |

### customers_with_paid_orders

| customer_id | customer_name |
| --- | --- |
| 1 | Alex |
| 2 | Dana |
| 3 | Niki |
| 4 | Sam |

### customers_without_orders

| customer_id | customer_name |
| --- | --- |
| 5 | Zoe |

### correlated_order_count

| customer_id | customer_name | paid_orders |
| --- | --- | --- |
| 1 | Alex | 3 |
| 2 | Dana | 2 |
| 3 | Niki | 3 |
| 4 | Sam | 1 |
| 5 | Zoe | 0 |

## Ενότητα 07

### customer_revenue_cte

| customer_id | customer_name | revenue_cents |
| --- | --- | --- |
| 2 | Dana | 3800 |
| 1 | Alex | 3700 |
| 3 | Niki | 3450 |
| 4 | Sam | 480 |
| 5 | Zoe | 0 |

### same_revenue_with_derived_table

| customer_id | customer_name | revenue_cents |
| --- | --- | --- |
| 2 | Dana | 3800 |
| 1 | Alex | 3700 |
| 3 | Niki | 3450 |
| 4 | Sam | 480 |
| 5 | Zoe | 0 |

### large_paid_orders

| order_id | total_cents |
| --- | --- |
| 1004 | 2400 |
| 1006 | 1600 |
| 1007 | 1400 |
| 1001 | 1300 |

## Ενότητα 08

### order_ranks_with_ties

| order_id | total_cents | row_num | rank_with_gaps | rank_without_gaps |
| --- | --- | --- | --- | --- |
| 1004 | 2400 | 1 | 1 | 1 |
| 1006 | 1600 | 2 | 2 | 2 |
| 1007 | 1400 | 3 | 3 | 3 |
| 1001 | 1300 | 4 | 4 | 4 |
| 1005 | 1200 | 5 | 5 | 5 |
| 1008 | 1200 | 6 | 5 | 5 |
| 1003 | 1050 | 7 | 7 | 6 |
| 1002 | 800 | 8 | 8 | 7 |
| 1009 | 480 | 9 | 9 | 8 |

### customer_running_totals

| customer_id | order_id | order_date | total_cents | running_cents |
| --- | --- | --- | --- | --- |
| 1 | 1001 | 2026-01-03 | 1300 | 1300 |
| 1 | 1002 | 2026-01-06 | 800 | 2100 |
| 1 | 1006 | 2026-03-02 | 1600 | 3700 |
| 2 | 1004 | 2026-02-05 | 2400 | 2400 |
| 2 | 1007 | 2026-03-05 | 1400 | 3800 |
| 3 | 1003 | 2026-02-02 | 1050 | 1050 |
| 3 | 1005 | 2026-02-08 | 1200 | 2250 |
| 3 | 1008 | 2026-03-08 | 1200 | 3450 |
| 4 | 1009 | 2026-03-10 | 480 | 480 |

### month_over_month_change

| month | revenue_cents | previous_month_cents | change_cents |
| --- | --- | --- | --- |
| 2026-01 | 2100 | NULL | NULL |
| 2026-02 | 4650 | 2100 | 2550 |
| 2026-03 | 4680 | 4650 | 30 |

## Ενότητα 09

### begin_practice_transaction

Statement executed successfully.

### insert_product

Affected rows: 1

### read_inserted_product

| product_id | product_name | list_price_cents |
| --- | --- | --- |
| 99 | Practice folder | 400 |

### update_product

Affected rows: 1

### read_updated_product

| product_id | list_price_cents |
| --- | --- |
| 99 | 450 |

### before_delete

Statement executed successfully.

### delete_product

Affected rows: 1

### count_after_delete

| matching_products |
| --- |
| 0 |

### undo_delete

Statement executed successfully.

### read_restored_product

| product_id | list_price_cents |
| --- | --- |
| 99 | 450 |

### release_savepoint

Statement executed successfully.

### discard_practice_changes

Statement executed successfully.

### count_after_rollback

| matching_products |
| --- |
| 0 |

### create_temporary_notes

Statement executed successfully.

### begin_commit_example

Statement executed successfully.

### insert_temporary_note

Affected rows: 1

### commit_temporary_note

Statement executed successfully.

### read_committed_note

| note |
| --- |
| COMMIT keeps this row in the current connection |

### remove_temporary_notes

Statement executed successfully.

## Ενότητα 10

### paid_sales_overview

| paid_orders | paying_customers | units | revenue_cents | average_order_cents |
| --- | --- | --- | --- | --- |
| 9 | 4 | 34 | 11430 | 1270.0 |

### monthly_paid_revenue

| month | paid_orders | revenue_cents |
| --- | --- | --- |
| 2026-01 | 2 | 2100 |
| 2026-02 | 3 | 4650 |
| 2026-03 | 4 | 4680 |

### all_customers_revenue

| customer_id | customer_name | paid_orders | revenue_cents |
| --- | --- | --- | --- |
| 2 | Dana | 2 | 3800 |
| 1 | Alex | 3 | 3700 |
| 3 | Niki | 3 | 3450 |
| 4 | Sam | 1 | 480 |
| 5 | Zoe | 0 | 0 |

### product_revenue_including_unsold

| product_name | category | units | revenue_cents |
| --- | --- | --- | --- |
| Bottle | Home | 3 | 3600 |
| Notebook | Stationery | 9 | 3150 |
| Mug | Home | 3 | 2400 |
| Pen | Stationery | 19 | 2280 |
| Sticker | Accessories | 0 | 0 |
