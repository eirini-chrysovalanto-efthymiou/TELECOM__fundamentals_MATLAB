# C Fundamentals & Numerical Practice

Οκτώ ανεξάρτητα παραδείγματα C17 για εξάσκηση σε βασικά θέματα του μαθήματος προγραμματισμού. Κάθε αρχείο έχει μικρές συναρτήσεις και ξεχωριστό `main()`. Είναι νέα παραδείγματα επανάληψης, όχι παλιές υποβληθείσες εργασίες.

| # | Θέμα | Κώδικας | Οδηγός |
| --- | --- | --- | --- |
| 01 | Τύποι, printf, είσοδος και μετατροπή αριθμού | [01_types_io.c](examples/01_types_io.c) | [Τύποι και είσοδος](docs/01-types_io.md) |
| 02 | Συνθήκες, for, while και do-while | [02_conditions_loops.c](examples/02_conditions_loops.c) | [Έλεγχος ροής](docs/02-conditions_loops.md) |
| 03 | Συναρτήσεις, return, ΜΚΔ και πολυώνυμο | [03_functions.c](examples/03_functions.c) | [Συναρτήσεις](docs/03-functions.md) |
| 04 | Πίνακες, strings, sizeof και snprintf | [04_arrays_strings.c](examples/04_arrays_strings.c) | [Πίνακες και strings](docs/04-arrays_strings.md) |
| 05 | Διανύσματα, εσωτερικό γινόμενο και ανάστροφος πίνακας | [05_vectors_matrices.c](examples/05_vectors_matrices.c) | [Αριθμητικοί υπολογισμοί](docs/05-vectors_matrices.md) |
| 06 | Δείκτες, malloc, ιδιοκτησία μνήμης και free | [06_pointers_memory.c](examples/06_pointers_memory.c) | [Δείκτες και μνήμη](docs/06-pointers_memory.md) |
| 07 | struct, typedef και πίνακας μετρήσεων | [07_structs.c](examples/07_structs.c) | [Δομές](docs/07-structs.md) |
| 08 | FILE, fopen, fgets, fclose και σφάλματα | [08_files.c](examples/08_files.c) | [Αρχεία](docs/08-files.md) |

## Μεταγλώττιση και εκτέλεση

Χρειάζεται GCC ή Clang με υποστήριξη C17. Από τον φάκελο `c-learning-path`:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -Werror examples/03_functions.c -lm -o functions_demo
./functions_demo
```

Αναμενόμενο αποτέλεσμα:

```text
gcd(48, 18): 6
p(2): 3.00
```

Για το παράδειγμα αρχείων:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -Werror examples/08_files.c -lm -o files_demo
./files_demo data/measurements.txt
```

```text
Count: 4
Mean: 2.500000
```

Σε Windows με GCC/MinGW χρησιμοποίησε κατάληξη `.exe` στην έξοδο και αντίστοιχη εντολή εκτέλεσης. Δεν απαιτείται συγκεκριμένο μέγεθος `double` για τους ελέγχους· το `sizeof` του πρώτου παραδείγματος εμφανίζει την τιμή της πλατφόρμας.

## Έλεγχοι

Με Python 3 και GCC/Clang διαθέσιμο στο PATH:

```sh
python -m unittest discover -s tests -v
```

Οι **13 έλεγχοι** μεταγλωττίζουν και τα οκτώ αρχεία, ελέγχουν αποτελέσματα και άκυρη είσοδο, δοκιμάζουν συναρτήσεις σε όρια και εκτελούν κώδικα με UndefinedBehaviorSanitizer. Χρησιμοποιούνται `-Wall -Wextra -Wpedantic -Werror` και `-fsanitize=undefined`.

Οι αριθμητικές συναρτήσεις είναι μικρά παραδείγματα με έγκυρους πίνακες και σωστά μήκη που παρέχονται από τον καλούντα. Ο parser απορρίπτει NaN/άπειρο. Το παράδειγμα αρχείου δέχεται ένα πεπερασμένο αριθμό ανά γραμμή, απορρίπτει κενά/άκυρα αρχεία και υπερβολικά μεγάλες γραμμές, και δημιουργεί προαιρετικό αρχείο εξόδου μόνο αν δεν υπάρχει ήδη. Δεν είναι βιβλιοθήκη αριθμητικών υπολογισμών για χρήση παραγωγής.
