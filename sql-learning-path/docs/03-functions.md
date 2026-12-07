# 03 · Συναρτήσεις και υπολογιζόμενες στήλες

[02 · Προηγούμενο](./02-filtering.md) · [04 · Επόμενο](./04-aggregation.md)

## Τι περιλαμβάνει

UPPER, LENGTH, SUBSTR, ROUND, strftime, CASE και COALESCE.

SQL: [03_functions.sql](../sql/03_functions.sql)

## Εκτέλεση

Από τον φάκελο `sql-learning-path`:

```sh
python -m sql_practice --unit 03
```

Το COALESCE δίνει ετικέτα στην άγνωστη πόλη χωρίς να αλλάζει το αποθηκευμένο NULL. Το CASE δημιουργεί μια κατηγορία τιμής. Το strftime είναι σύνταξη SQLite· για MySQL δες τις σημειώσεις μεταφοράς.

## Ελεγμένο παράδειγμα: `text_and_nulls`

| customer_id | name_upper | city_label | name_length |
| --- | --- | --- | --- |
| 1 | ALEX | Ioannina | 4 |
| 2 | DANA | Athens | 4 |
| 3 | NIKI | Thessaloniki | 4 |
| 4 | SAM | Unknown | 3 |
| 5 | ZOE | Patras | 3 |

Τα [πλήρη αποτελέσματα](../examples/results.md) περιλαμβάνουν όλα τα queries του κεφαλαίου. Οι τιμές `_cents` εκφράζονται σε λεπτά του ευρώ.

## Μικρή άσκηση

Στο CASE βάλε όριο 800 cents και υπολόγισε ποια προϊόντα αλλάζουν κατηγορία.

## Συνηθισμένη παγίδα

Σύγχυση ανάμεσα στην τιμή που αποθηκεύεται και στη μορφοποιημένη στήλη ενός SELECT.

## Έλεγχοι

```sh
python -m unittest discover -s tests -v
```

Η [σουίτα ελέγχων](../tests/test_sql.py) επαληθεύει γνωστά αποτελέσματα, περιορισμούς και τη συμπεριφορά των συναλλαγών.
