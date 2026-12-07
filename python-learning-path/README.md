# Python Fundamentals & Data Analysis

**Μία οργανωμένη διαδρομή εξάσκησης: βασική Python → NumPy → Pandas → γραφήματα → συνδυαστική εφαρμογή.**

Τα δέκα κεφάλαια έχουν εκτελέσιμο κώδικα, ελληνικό οδηγό, αναμενόμενα αποτελέσματα και μικρή άσκηση κατανόησης. Τα παραδείγματα χρησιμοποιούν κοινό θέμα — προϊόντα και πωλήσεις — ώστε οι έννοιες να συνδέονται μεταξύ τους.

Πρόκειται για νέα προσωπική συλλογή εξάσκησης, οργανωμένη γύρω από τα θέματα της εκπαιδευτικής διαδρομής Python και Data Analysis. Περιλαμβάνει υλικό επανάληψης και προετοιμασίας· η παρουσία ενός κεφαλαίου δεν δηλώνει ολοκλήρωση αξιολόγησης. Ο κώδικας και οι ασκήσεις είναι παραδείγματα του portfolio, όχι αναδημοσίευση υλικού ή απαντήσεων εξετάσεων της Workearly.

## Ξεκίνημα

Χρειάζεται **Python 3.11+**. Οι έλεγχοι εκτελέστηκαν με Python 3.12. Άνοιξε terminal μέσα στον φάκελο `python-learning-path`:

```sh
python -m venv .venv
```

Ενεργοποίηση σε Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Ενεργοποίηση σε macOS / Linux:

```sh
source .venv/bin/activate
```

Έπειτα:

```sh
python -m pip install -r requirements.txt
python -m python_practice.unit01_basics
```

Όλες οι εντολές `python -m ...` εκτελούνται από αυτόν τον φάκελο. Δεν απαιτούνται λογαριασμοί ή API keys. Τα κεφάλαια 01–06 χρησιμοποιούν μόνο την standard library· οι επιπλέον βιβλιοθήκες χρησιμοποιούνται από το 07 και μετά.

## Η διαδρομή, ανά ενότητα

| # | Ενότητα | Κώδικας | Ελληνικός οδηγός |
| --- | --- | --- | --- |
| 01 | Μεταβλητές, τύποι, strings, slicing και f-strings | [unit01_basics.py](python_practice/unit01_basics.py) | [Βασικά Python](docs/01-basics.md) |
| 02 | Lists, tuples, dictionaries, sets και comprehensions | [unit02_collections.py](python_practice/unit02_collections.py) | [Δομές δεδομένων](docs/02-collections.md) |
| 03 | Συνθήκες, for/while, break και continue | [unit03_control_flow.py](python_practice/unit03_control_flow.py) | [Έλεγχος ροής](docs/03-control_flow.md) |
| 04 | Συναρτήσεις, ορίσματα, return και επαναχρησιμοποίηση | [unit04_functions.py](python_practice/unit04_functions.py) | [Συναρτήσεις](docs/04-functions.md) |
| 05 | Regex: έλεγχος, εξαγωγή και αντικατάσταση κειμένου | [unit05_regex.py](python_practice/unit05_regex.py) | [Κανονικές εκφράσεις](docs/05-regex.md) |
| 06 | CSV, JSON, pathlib και exceptions | [unit06_files_errors.py](python_practice/unit06_files_errors.py) | [Αρχεία και σφάλματα](docs/06-files_errors.md) |
| 07 | NumPy: πίνακες, μάσκες, άξονες και broadcasting | [unit07_numpy.py](python_practice/unit07_numpy.py) | [NumPy](docs/07-numpy.md) |
| 08 | Pandas: επιλογή, καθαρισμός, GroupBy, merge και χρονοσειρές | [unit08_pandas.py](python_practice/unit08_pandas.py) | [Pandas](docs/08-pandas.md) |
| 09 | Matplotlib και Plotly: στατικά και διαδραστικά γραφήματα | [unit09_visualisation.py](python_practice/unit09_visualisation.py) | [Οπτικοποίηση](docs/09-visualisation.md) |
| 10 | Ανάλυση πωλήσεων από το αρχικό CSV μέχρι τα reports | [unit10_case_study.py](python_practice/unit10_case_study.py) | [Συνδυαστική εφαρμογή](docs/10-case_study.md) |

Για το επόμενο κεφάλαιο αλλάζεις το όνομα του module, για παράδειγμα:

```sh
python -m python_practice.unit07_numpy
python -m python_practice.unit08_pandas
python -m python_practice.unit09_visualisation
```

Κάθε αρχείο διαχωρίζει τις συναρτήσεις από το `main()`. Έτσι οι συναρτήσεις μπορούν να εισαχθούν σε άλλο κεφάλαιο ή σε test χωρίς να εκτελεστεί αυτόματα το παράδειγμα.

## Συνδυαστική εφαρμογή: Retail Data Analysis

```sh
python -m python_practice.unit10_case_study
```

Η εφαρμογή διαβάζει τα [orders.csv](data/orders.csv) και [stores.csv](data/stores.csv), ελέγχει τις εγγραφές, υπολογίζει έσοδα και εξάγει στον φάκελο `output/case_study`:

| Αρχείο | Περιεχόμενο |
| --- | --- |
| `clean_orders.csv` | Καθαρά δεδομένα και υπολογισμένο έσοδο ανά παραγγελία |
| `revenue_by_store.csv` | Πλήθος παραγγελιών, τεμάχια και έσοδα ανά κατάστημα |
| `monthly_revenue.csv` | Συνολικά έσοδα ανά μήνα |
| `summary.json` | Βασικά στατιστικά και αναφορά καθαρισμού |
| `retail_overview.svg` | Τέσσερα γραφήματα Matplotlib σε ένα αρχείο |
| `revenue_interactive.html` | Διαδραστικό γράφημα Plotly με hover και zoom |

Τα δεδομένα είναι **συνθετικά**. Κάθε γραμμή αντιστοιχεί σε μία παραγγελία ενός είδους. Υπάρχει σκόπιμα μία διπλή και τρεις άκυρες εγγραφές για την άσκηση καθαρισμού.

| Έλεγχος αποτελέσματος | Αναμενόμενη τιμή |
| --- | --- |
| Αρχικές γραμμές | 14 |
| Πανομοιότυπα διπλότυπα | 1 |
| Άκυρες εγγραφές | 3 |
| Καθαρές παραγγελίες | 10 |
| Τεμάχια | 34 |
| Συνολικά έσοδα | 114,30 EUR |
| Μέσο έσοδο ανά παραγγελία | 11,43 EUR |
| City shop | 62,80 EUR |
| Campus shop | 51,50 EUR |

![Σύνοψη πωλήσεων με συνθετικά δεδομένα](examples/case_study/retail_overview.svg)

Δες επίσης τα [έτοιμα αποτελέσματα](examples/case_study) και το [summary.json](examples/case_study/summary.json). Για το Plotly HTML χρειάζεται σύνδεση στο internet, επειδή φορτώνει το Plotly.js από CDN. Τα CSV, JSON και SVG λειτουργούν τοπικά.

Για δικό σου αντίγραφο δεδομένων, κράτησε τις ίδιες στήλες:

```sh
python -m python_practice.unit10_case_study --orders data/my_orders.csv --stores data/stores.csv --output output/my_analysis
```

Τα reports με τα ίδια ονόματα στον επιλεγμένο φάκελο εξόδου αντικαθίστανται. Χρησιμοποίησε νέο φάκελο όταν θέλεις να κρατήσεις προηγούμενα αποτελέσματα. Οι υπολογισμοί χρησιμοποιούν floats για εκπαιδευτική ανάλυση· δεν είναι λογιστικό σύστημα. Τα έσοδα δεν περιλαμβάνουν αφαίρεση κόστους και δεν εκφράζουν κέρδη.

## Έλεγχοι

```sh
python -m unittest discover -s tests -v
```

Οι **19 έλεγχοι** καλύπτουν γνωστά αριθμητικά αποτελέσματα, σύνορα συνθηκών, άκυρα δεδομένα, regex, μηδενική διασπορά, μη μεταβολή των αρχικών δεδομένων, προστασία από πολλαπλασιασμό γραμμών σε merge και ολόκληρη την εξαγωγή των reports. Το GitHub Actions εκτελεί τη σουίτα και όλα τα κεφάλαια.

## Πώς να το μελετήσεις

1. Τρέξε το κεφάλαιο και διάβασε τον αντίστοιχο οδηγό.
2. Πρόβλεψε το αποτέλεσμα μιας μικρής αλλαγής πριν την εκτελέσεις.
3. Κάνε τη μικρή άσκηση και απάντησε στην ερώτηση κατανόησης.
4. Στο τέλος ακολούθησε τις κλήσεις της εφαρμογής 10 προς τις συναρτήσεις των προηγούμενων κεφαλαίων.

Το [SignalScope](../projects/signalscope/README.md) είναι μια ξεχωριστή εφαρμογή Python/SQLite με θέμα τις τηλεπικοινωνίες. Η παρούσα ενότητα εστιάζει στη σταδιακή εκμάθηση της Python και των βιβλιοθηκών ανάλυσης.
