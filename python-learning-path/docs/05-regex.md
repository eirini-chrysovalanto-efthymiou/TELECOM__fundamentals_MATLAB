# 05 · Κανονικές εκφράσεις

[Προηγούμενο](./04-functions.md) · [Επόμενο](./06-files_errors.md)

## Τι περιλαμβάνει

re.compile, fullmatch, findall, sub, character classes, quantifiers και lookarounds.

## Κώδικας και εκτέλεση

Αρχείο: [unit05_regex.py](../python_practice/unit05_regex.py). Από τον φάκελο `python-learning-path`:

```sh
python -m python_practice.unit05_regex
```

Το fullmatch ελέγχει ολόκληρη την είσοδο. Η εξαγωγή κωδικών δεν πρέπει να κρατά το AB-123 ως απόσπασμα του AB-1234. Τα lookarounds ελέγχουν τα σύνορα χωρίς να καταναλώνουν χαρακτήρες.

Ενδεικτικό αποτέλεσμα:

```text
Extracted codes: ['AB-123', 'CD-456']
```

## Μικρή άσκηση

Δοκίμασε AB-123, ab-123, AB-1234 και XAB-123. Μόνο το πρώτο πρέπει να γίνει δεκτό από τον έλεγχο πλήρους κωδικού.

## Έλεγχος κατανόησης

Πότε θέλεις fullmatch και πότε findall;

Οι αριθμητικοί και λειτουργικοί έλεγχοι βρίσκονται στο [tests/test_units.py](../tests/test_units.py). Εκτέλεση όλης της σουίτας:

```sh
python -m unittest discover -s tests -v
```
