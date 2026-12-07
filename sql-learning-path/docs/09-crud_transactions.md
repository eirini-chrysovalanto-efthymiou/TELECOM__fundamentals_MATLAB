# 09 · CRUD και συναλλαγές

[08 · Προηγούμενο](./08-windows.md) · [10 · Επόμενο](./10-case_study.md)

## Τι περιλαμβάνει

INSERT, SELECT, UPDATE, DELETE, BEGIN, SAVEPOINT, ROLLBACK TO, RELEASE και COMMIT.

SQL: [09_crud_transactions.sql](../sql/09_crud_transactions.sql)

## Εκτέλεση

Από τον φάκελο `sql-learning-path`:

```sh
python -m sql_practice --unit 09
```

Το προϊόν 99 εισάγεται, αλλάζει τιμή, διαγράφεται και αποκαθίσταται μέσω savepoint. Το τελικό ROLLBACK αναιρεί όλες τις αλλαγές στον βασικό πίνακα. Ύστερα το COMMIT επιδεικνύεται σε προσωρινό πίνακα, ο οποίος αφαιρείται πριν ολοκληρωθεί το κεφάλαιο.

## Ελεγμένο παράδειγμα: `read_restored_product`

| product_id | list_price_cents |
| --- | --- |
| 99 | 450 |

Τα [πλήρη αποτελέσματα](../examples/results.md) περιλαμβάνουν όλα τα queries του κεφαλαίου. Οι τιμές `_cents` εκφράζονται σε λεπτά του ευρώ.

## Μικρή άσκηση

Ακολούθησε τις τιμές: εισαγωγή 400, ενημέρωση 450, μετά το DELETE καμία γραμμή, μετά το ROLLBACK TO πάλι 450.

## Συνηθισμένη παγίδα

UPDATE ή DELETE χωρίς κατάλληλο WHERE. Σε πραγματική βάση χρειάζονται ξεχωριστός έλεγχος στόχου και εξουσιοδότηση.

## Έλεγχοι

```sh
python -m unittest discover -s tests -v
```

Η [σουίτα ελέγχων](../tests/test_sql.py) επαληθεύει γνωστά αποτελέσματα, περιορισμούς και τη συμπεριφορά των συναλλαγών.
