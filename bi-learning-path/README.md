# BI Foundations · Power BI, Tableau & a Small Data Warehouse

Εκπαιδευτικό υλικό για μοντέλο αστέρα, ETL, πίνακες διαστάσεων και KPIs, με κοινά συνθετικά δεδομένα πωλήσεων. Περιλαμβάνει εκτελέσιμο pipeline Python/SQLite, Power Query M, DAX measures και οδηγίες calculated fields/dashboard για Tableau.

**Τι έχει επαληθευτεί:** η εισαγωγή/μετατροπή δεδομένων, το star schema, οι σχέσεις, η ημερολογιακή διάσταση και τα αριθμητικά KPIs μέσω Python/SQLite και έξι tests. **Τα M/DAX και τα Tableau calculated fields χρειάζονται εκτέλεση στις αντίστοιχες εφαρμογές.** Δεν περιλαμβάνεται έτοιμο και ελεγμένο `.pbix` ή `.twbx`.

## Αποτέλεσμα: retail sales scorecard

![Συνθετικές πωλήσεις: €114,30 έσοδα, 9 πληρωμένες παραγγελίες και έσοδα ανά μήνα και κατηγορία](examples/model/retail-scorecard.svg)

Ο πίνακας χρησιμοποιεί τα παραγόμενα [FactSales](examples/model/FactSales.csv) και [DimProduct](examples/model/DimProduct.csv). Τα συνολικά έσοδα, οι παραγγελίες, τα τεμάχια και τα μηνιαία ποσά συμφωνούν με τα [αποτελέσματα αναφοράς](examples/model/reference_kpis.json). Οι κατηγορίες Home (€60,00) και Stationery (€54,30) αθροίζουν στα ίδια €114,30. Το scorecard είναι στατική απεικόνιση των επαληθευμένων συνθετικών δεδομένων, όχι εγγενές report Power BI ή Tableau.

## Κεφάλαια

| Ενότητα | Υλικό |
| --- | --- |
| 01 · ETL και έλεγχος εισόδου | [etl.py](etl.py), [αρχικά δεδομένα](data) και [οδηγός ETL](docs/01-etl.md) |
| 02 · Data Warehouse, star schema και OLAP | [schema.sql](warehouse/schema.sql) και [μοντέλο / grain](docs/02-model.md) |
| 03 · Power BI, Power Query και DAX | [οδηγός εισαγωγής](power-bi/README.md), [M queries](power-bi), [measures.dax](power-bi/measures.dax) |
| 04 · Tableau, calculated fields και dashboard | [οδηγός Tableau](tableau/README.md) και [calculated fields](tableau/calculated-fields.md) |
| 05 · KPIs και έλεγχος συμφωνίας | [reference KPIs](examples/model/reference_kpis.json), [SQL υπολογισμός](warehouse/kpis.sql), [έλεγχος παρουσίασης](docs/05-validation.md) |

## Εκτέλεση

Από αυτόν τον φάκελο, με Python 3.10+ και χωρίς pip packages:

```sh
python -m unittest discover -s tests -v
python etl.py --output output/model
```

Παράγονται τέσσερα CSV, μία βάση SQLite και αναφορά ελέγχου. Για νέα εκτέλεση χρησιμοποίησε νέο φάκελο εξόδου· υπάρχον μοντέλο δεν αντικαθίσταται. Τα [έτοιμα CSV](examples/model) μπορούν να εισαχθούν απευθείας στο Power BI ή στο Tableau.

| Μέτρηση | Αναμενόμενο |
| --- | --- |
| Αρχικές γραμμές ειδών | 12 |
| Γραμμές pending/cancelled που εξαιρούνται | 2 |
| Γραμμές FactSales | 10 |
| Διαφορετικές πληρωμένες παραγγελίες | 9 |
| Πληρωμένοι πελάτες / διαθέσιμοι πελάτες στη διάσταση | 4 / 5 |
| Έσοδα | 114,30 EUR |
| Μέσο έσοδο ανά παραγγελία | 12,70 EUR |
| Τεμάχια | 34 |
| Ημερολογιακή διάσταση | 365 συνεχόμενες ημέρες του 2026 |

Το grain του fact table είναι **ένα προϊόν μέσα σε μία πληρωμένη παραγγελία**. Η μέτρηση παραγγελιών γίνεται με DISTINCTCOUNT/COUNTD και όχι με πλήθος γραμμών. Η πηγή είναι γραμμές ειδών: μια παραγγελία χωρίς είδη δεν αναπαρίσταται στο συγκεκριμένο dataset. Τα ποσά περιγράφουν έσοδα και όχι κέρδη.

Η ύλη είναι νέα συλλογή εξάσκησης. Δεν είναι παλιό report που είχε υποβληθεί σε εκπαίδευση ή εφαρμογή παραγωγής.
