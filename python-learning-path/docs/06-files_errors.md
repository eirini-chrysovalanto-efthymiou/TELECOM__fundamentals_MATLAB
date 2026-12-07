# 06 · Αρχεία και χειρισμός σφαλμάτων

[Προηγούμενο](./05-regex.md) · [Επόμενο](./07-numpy.md)

## Τι περιλαμβάνει

pathlib, with/open, csv.DictReader, JSON, try/except και raise.

## Κώδικας και εκτέλεση

Αρχείο: [unit06_files_errors.py](../python_practice/unit06_files_errors.py). Από τον φάκελο `python-learning-path`:

```sh
python -m python_practice.unit06_files_errors
```

Το CSV διαβάζεται αρχικά ως κείμενο. Οι μετατροπές τύπων είναι ξεχωριστή απόφαση. Το with κλείνει το αρχείο, ενώ το raise ... from διατηρεί τη σχέση με το αρχικό σφάλμα.

Ενδεικτικό αποτέλεσμα:

```text
Read 14 raw records; preview saved to .../output/csv_preview.json
```

## Μικρή άσκηση

Άνοιξε το JSON που παράγεται. Μετά κάλεσε parse_quantity("1.5") και εξήγησε γιατί απορρίπτεται.

## Έλεγχος κατανόησης

Γιατί δεν κρύβουμε κάθε σφάλμα με ένα γενικό except χωρίς μήνυμα;

Οι αριθμητικοί και λειτουργικοί έλεγχοι βρίσκονται στο [tests/test_units.py](../tests/test_units.py). Εκτέλεση όλης της σουίτας:

```sh
python -m unittest discover -s tests -v
```
