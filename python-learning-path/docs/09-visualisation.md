# 09 · Matplotlib και Plotly

[Προηγούμενο](./08-pandas.md) · [Επόμενο](./10-case_study.md)

## Τι περιλαμβάνει

Bar chart, line chart, histogram, scatter, subplots, άξονες, labels και interactive hover.

## Κώδικας και εκτέλεση

Αρχείο: [unit09_visualisation.py](../python_practice/unit09_visualisation.py). Από τον φάκελο `python-learning-path`:

```sh
python -m python_practice.unit09_visualisation
```

Τα τέσσερα στατικά γραφήματα απαντούν διαφορετικές ερωτήσεις. Το SVG ανοίγει χωρίς σύνδεση. Το Plotly HTML χρησιμοποιεί CDN και χρειάζεται internet για τη βιβλιοθήκη γραφημάτων.

Ενδεικτικό αποτέλεσμα:

```text
Saved: .../output/retail_overview.svg και .../output/revenue_interactive.html
```

## Μικρή άσκηση

Σύγκρινε το histogram εσόδων ανά παραγγελία με το bar chart ανά κατάστημα. Εξήγησε τι μετρά κάθε άξονας.

## Έλεγχος κατανόησης

Γιατί ένα scatter ποσότητας/εσόδου δεν αποδεικνύει αιτιώδη σχέση;

Οι αριθμητικοί και λειτουργικοί έλεγχοι βρίσκονται στο [tests/test_units.py](../tests/test_units.py). Εκτέλεση όλης της σουίτας:

```sh
python -m unittest discover -s tests -v
```
