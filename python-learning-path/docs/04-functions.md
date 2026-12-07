# 04 · Συναρτήσεις και επαναχρησιμοποίηση

[Προηγούμενο](./03-control_flow.md) · [Επόμενο](./05-regex.md)

## Τι περιλαμβάνει

Ορίσματα, προεπιλεγμένες τιμές, keyword-only όρισμα, return, docstrings, mean και median.

## Κώδικας και εκτέλεση

Αρχείο: [unit04_functions.py](../python_practice/unit04_functions.py). Από τον φάκελο `python-learning-path`:

```sh
python -m python_practice.unit04_functions
```

Η describe_values επιστρέφει dictionary αντί να τυπώνει εσωτερικά. Έτσι μπορεί να χρησιμοποιηθεί και από άλλο πρόγραμμα. Η έκπτωση επιστρέφει αριθμό και η στρογγυλοποίηση εμφάνισης γίνεται στο f-string.

Ενδεικτικό αποτέλεσμα:

```text
20% discount on 12 EUR: 9.60 EUR
```

## Μικρή άσκηση

Υπολόγισε describe_values([1, 2, 3, 10]). Ο μέσος είναι 4 και η διάμεσος 2.5.

## Έλεγχος κατανόησης

Γιατί ο μέσος αλλάζει περισσότερο από τη διάμεσο όταν προστεθεί μια πολύ μεγάλη τιμή;

Οι αριθμητικοί και λειτουργικοί έλεγχοι βρίσκονται στο [tests/test_units.py](../tests/test_units.py). Εκτέλεση όλης της σουίτας:

```sh
python -m unittest discover -s tests -v
```
