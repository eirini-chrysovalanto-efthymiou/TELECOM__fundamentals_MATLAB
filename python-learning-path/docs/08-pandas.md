# 08 · Pandas και καθαρισμός δεδομένων

[Προηγούμενο](./07-numpy.md) · [Επόμενο](./09-visualisation.md)

## Τι περιλαμβάνει

read_csv, head, dtypes, isna, loc/iloc, describe, duplicates, coercion, sort, apply, GroupBy, merge και resample.

## Κώδικας και εκτέλεση

Αρχείο: [unit08_pandas.py](../python_practice/unit08_pandas.py). Από τον φάκελο `python-learning-path`:

```sh
python -m python_practice.unit08_pandas
```

Η clean_orders αφαιρεί πανομοιότυπες διπλές γραμμές, απορρίπτει συγκρουόμενα IDs και ελέγχει ημερομηνίες και αριθμητικά πεδία. Το merge χρησιμοποιεί validate="many_to_one" για να μην πολλαπλασιαστούν κατά λάθος οι παραγγελίες.

Ενδεικτικό αποτέλεσμα:

```text
Cleaning audit: {'raw_rows': 14, 'duplicate_rows': 1, 'invalid_rows': 3, 'clean_rows': 10}
```

## Μικρή άσκηση

Εντόπισε τις τρεις άκυρες γραμμές στο CSV και αιτιολόγησε χωριστά γιατί απορρίπτεται η καθεμία.

## Έλεγχος κατανόησης

Πώς μπορούν διπλά store_id στον πίνακα stores να φουσκώσουν το σύνολο μετά από merge;

Οι αριθμητικοί και λειτουργικοί έλεγχοι βρίσκονται στο [tests/test_units.py](../tests/test_units.py). Εκτέλεση όλης της σουίτας:

```sh
python -m unittest discover -s tests -v
```
