# 04 · GROUP BY και συγκεντρωτικά

[03 · Προηγούμενο](./03-functions.md) · [05 · Επόμενο](./05-joins.md)

## Τι περιλαμβάνει

COUNT, SUM, AVG μέσω υποερωτημάτων των επόμενων ενοτήτων, GROUP BY και HAVING.

SQL: [04_aggregation.sql](../sql/04_aggregation.sql)

## Εκτέλεση

Από τον φάκελο `sql-learning-path`:

```sh
python -m sql_practice --unit 04
```

Το WHERE φιλτράρει εγγραφές πριν από την ομαδοποίηση. Το HAVING φιλτράρει ομάδες. Το COUNT(*) μετρά γραμμές, το COUNT(city) μόνο μη NULL πόλεις και το COUNT(DISTINCT order_id) διαφορετικές παραγγελίες.

## Ελεγμένο παράδειγμα: `paid_order_statistics`

| paid_orders | item_lines | units | revenue_cents |
| --- | --- | --- | --- |
| 9 | 10 | 34 | 11430 |

Τα [πλήρη αποτελέσματα](../examples/results.md) περιλαμβάνουν όλα τα queries του κεφαλαίου. Οι τιμές `_cents` εκφράζονται σε λεπτά του ευρώ.

## Μικρή άσκηση

Άλλαξε το HAVING σε COUNT(*) >= 3. Πρέπει να εμφανιστούν οι πελάτες 1 και 3.

## Συνηθισμένη παγίδα

Μέτρηση παραγγελιών με COUNT(*) μετά από JOIN με γραμμές ειδών.

## Έλεγχοι

```sh
python -m unittest discover -s tests -v
```

Η [σουίτα ελέγχων](../tests/test_sql.py) επαληθεύει γνωστά αποτελέσματα, περιορισμούς και τη συμπεριφορά των συναλλαγών.
