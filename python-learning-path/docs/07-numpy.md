# 07 · NumPy και αριθμητικοί πίνακες

[Προηγούμενο](./06-files_errors.md) · [Επόμενο](./08-pandas.md)

## Τι περιλαμβάνει

ndarray, dtype, reshape, indexing, masks, axis, transpose, @, broadcasting και seeded RNG.

## Κώδικας και εκτέλεση

Αρχείο: [unit07_numpy.py](../python_practice/unit07_numpy.py). Από τον φάκελο `python-learning-path`:

```sh
python -m python_practice.unit07_numpy
```

Ο axis=0 υπολογίζει στατιστικά ανά στήλη. Στην τυποποίηση αφαιρούμε τους μέσους και διαιρούμε με population standard deviation (ddof=0). Μια σταθερή στήλη γίνεται μηδενική.

Ενδεικτικό αποτέλεσμα:

```text
row_sums: [10. 26. 42.]
```

## Μικρή άσκηση

Δώσε στην standardise_columns τον πίνακα [[1,5],[2,5],[3,5]]. Η δεύτερη στήλη πρέπει να γίνει [0,0,0].

## Έλεγχος κατανόησης

Ποια διαφορά έχουν data * data και data @ data.T;

Οι αριθμητικοί και λειτουργικοί έλεγχοι βρίσκονται στο [tests/test_units.py](../tests/test_units.py). Εκτέλεση όλης της σουίτας:

```sh
python -m unittest discover -s tests -v
```
