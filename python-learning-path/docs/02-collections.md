# 02 · Δομές δεδομένων

[Προηγούμενο](./01-basics.md) · [Επόμενο](./03-control_flow.md)

## Τι περιλαμβάνει

Λίστες, tuples, dictionaries, sets, slicing, unpacking και comprehensions.

## Κώδικας και εκτέλεση

Αρχείο: [unit02_collections.py](../python_practice/unit02_collections.py). Από τον φάκελο `python-learning-path`:

```sh
python -m python_practice.unit02_collections
```

Η count_products καθαρίζει τα ονόματα και χρησιμοποιεί dictionary για το πλήθος. Το set αφαιρεί επαναλήψεις, ενώ η sorted δίνει σταθερή σειρά εμφάνισης.

Ενδεικτικό αποτέλεσμα:

```text
Counts: {'notebook': 2, 'pen': 2, 'mug': 1}
```

## Μικρή άσκηση

Πρόσθεσε άλλη μία εγγραφή " PEN ". Το πλήθος για pen πρέπει να γίνει 3, χωρίς να προστεθεί νέο κλειδί.

## Έλεγχος κατανόησης

Γιατί ένα set δεν αντικαθιστά το dictionary που κρατάει πλήθη;

Οι αριθμητικοί και λειτουργικοί έλεγχοι βρίσκονται στο [tests/test_units.py](../tests/test_units.py). Εκτέλεση όλης της σουίτας:

```sh
python -m unittest discover -s tests -v
```
