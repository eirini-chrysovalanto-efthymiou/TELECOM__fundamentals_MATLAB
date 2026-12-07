# 01 · Βασικά Python και strings

[Αρχή διαδρομής](../README.md) · [Επόμενο](./02-collections.md)

## Τι περιλαμβάνει

Μεταβλητές, int/float/bool/str, μετατροπές τύπων, strip/lower/title, slicing και f-strings.

## Κώδικας και εκτέλεση

Αρχείο: [unit01_basics.py](../python_practice/unit01_basics.py). Από τον φάκελο `python-learning-path`:

```sh
python -m python_practice.unit01_basics
```

Δες πώς το αρχικό κείμενο καθαρίζεται και πώς υπολογίζεται η συνολική τιμή. Η μορφοποίηση .2f αλλάζει την εμφάνιση, όχι την τιμή που αποθηκεύεται.

Ενδεικτικό αποτέλεσμα:

```text
2 × 3.50 EUR = 7.00 EUR
```

## Μικρή άσκηση

Άλλαξε την ποσότητα σε 3 και την τιμή σε 1.20. Το σύνολο πρέπει να εμφανιστεί 3.60 EUR.

## Έλεγχος κατανόησης

Ποια διαφορά έχουν το 2, το 2.0 και το "2";

Οι αριθμητικοί και λειτουργικοί έλεγχοι βρίσκονται στο [tests/test_units.py](../tests/test_units.py). Εκτέλεση όλης της σουίτας:

```sh
python -m unittest discover -s tests -v
```
