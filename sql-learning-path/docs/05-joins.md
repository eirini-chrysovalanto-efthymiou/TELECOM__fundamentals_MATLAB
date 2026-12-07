# 05 · Συνδέσεις πινάκων

[04 · Προηγούμενο](./04-aggregation.md) · [06 · Επόμενο](./06-subqueries.md)

## Τι περιλαμβάνει

INNER JOIN, LEFT JOIN, aliases, join keys και εύρεση μη αντιστοιχισμένων εγγραφών.

SQL: [05_joins.sql](../sql/05_joins.sql)

## Εκτέλεση

Από τον φάκελο `sql-learning-path`:

```sh
python -m sql_practice --unit 05
```

Ο πελάτης Zoe πρέπει να παραμείνει με μηδέν πληρωμένες παραγγελίες. Γι’ αυτό ο έλεγχος status βρίσκεται στο ON του LEFT JOIN. Το COUNT(o.order_id) επιστρέφει 0 για τη μη αντιστοιχισμένη εγγραφή.

## Ελεγμένο παράδειγμα: `customers_including_zero_orders`

| customer_id | customer_name | paid_orders |
| --- | --- | --- |
| 1 | Alex | 3 |
| 2 | Dana | 2 |
| 3 | Niki | 3 |
| 4 | Sam | 1 |
| 5 | Zoe | 0 |

Τα [πλήρη αποτελέσματα](../examples/results.md) περιλαμβάνουν όλα τα queries του κεφαλαίου. Οι τιμές `_cents` εκφράζονται σε λεπτά του ευρώ.

## Μικρή άσκηση

Μετέφερε προσωρινά το φίλτρο status από το ON σε WHERE και παρατήρησε ποιος πελάτης χάνεται.

## Συνηθισμένη παγίδα

Φίλτρο δεξιού πίνακα στο WHERE που ακυρώνει στην πράξη τη διατήρηση των NULL του LEFT JOIN.

## Έλεγχοι

```sh
python -m unittest discover -s tests -v
```

Η [σουίτα ελέγχων](../tests/test_sql.py) επαληθεύει γνωστά αποτελέσματα, περιορισμούς και τη συμπεριφορά των συναλλαγών.
