# 01 · Τύποι και είσοδος

[Περιεχόμενα](../README.md) · [Κώδικας](../examples/01_types_io.c)

## Έννοιες

int, double, char, printf, sizeof, strtod και έλεγχος εισόδου.

Το strtod επιστρέφει και το σημείο όπου σταμάτησε η μετατροπή. Έτσι απορρίπτονται είσοδοι όπως 2bad. Το sizeof επιστρέφει size_t, που τυπώνεται με %zu.

## Εκτέλεση

Από τον φάκελο `c-learning-path`:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -Werror examples/01_types_io.c -lm -o practice_demo
./practice_demo 2.5
```

Ενδεικτικό αποτέλεσμα:

```text
Language: C | count: 4 | value: 2.50
```

## Μικρή άσκηση

Δοκίμασε NaN, 2bad και έναν έγκυρο αρνητικό αριθμό. Οι πρώτες δύο περιπτώσεις πρέπει να απορριφθούν.

## Έλεγχοι

```sh
python -m unittest discover -s tests -v
```

Οι έλεγχοι μεταγλωττίζουν τον πραγματικό κώδικα και εκτελούν παραδείγματα και οριακές περιπτώσεις.
