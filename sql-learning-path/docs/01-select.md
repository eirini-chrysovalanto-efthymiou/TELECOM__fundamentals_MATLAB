# 01 · Επιλογή και ταξινόμηση

[Αρχή διαδρομής](../README.md) · [02 · Επόμενο](./02-filtering.md)

## Τι περιλαμβάνει

SELECT, aliases, DISTINCT, ORDER BY και LIMIT.

SQL: [01_select.sql](../sql/01_select.sql)

## Εκτέλεση

Από τον φάκελο `sql-learning-path`:

```sh
python -m sql_practice --unit 01
```

Το SELECT ορίζει τις στήλες αποτελέσματος. Το alias αλλάζει το όνομα εμφάνισης. Χωρίς ORDER BY δεν υπάρχει εγγυημένη σειρά· στο LIMIT η ταξινόμηση καθορίζει ποια είναι τα πρώτα αποτελέσματα.

## Ελεγμένο παράδειγμα: `product_catalogue`

| product_id | product_name | category | price_eur |
| --- | --- | --- | --- |
| 1 | Notebook | Stationery | 3.5 |
| 2 | Pen | Stationery | 1.2 |
| 3 | Mug | Home | 8.0 |
| 4 | Bottle | Home | 12.0 |
| 5 | Sticker | Accessories | 2.0 |

Τα [πλήρη αποτελέσματα](../examples/results.md) περιλαμβάνουν όλα τα queries του κεφαλαίου. Οι τιμές `_cents` εκφράζονται σε λεπτά του ευρώ.

## Μικρή άσκηση

Άλλαξε το LIMIT των τελευταίων πληρωμένων παραγγελιών σε 2. Πρέπει να μείνουν οι 1009 και 1008.

## Συνηθισμένη παγίδα

Χρήση LIMIT χωρίς ORDER BY όταν ζητούνται οι πιο πρόσφατες εγγραφές.

## Έλεγχοι

```sh
python -m unittest discover -s tests -v
```

Η [σουίτα ελέγχων](../tests/test_sql.py) επαληθεύει γνωστά αποτελέσματα, περιορισμούς και τη συμπεριφορά των συναλλαγών.
