# 05 · Διανύσματα και πίνακες

[Περιεχόμενα](../README.md) · [Κώδικας](../examples/05_vectors_matrices.c)

## Έννοιες

Εσωτερικό γινόμενο και ανάστροφος πίνακας με δύο βρόχους.

Το εσωτερικό γινόμενο αθροίζει γινόμενα αντίστοιχων στοιχείων. Στον ανάστροφο, το στοιχείο input[row][column] μεταφέρεται στο output[column][row].

## Εκτέλεση

Από τον φάκελο `c-learning-path`:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -Werror examples/05_vectors_matrices.c -lm -o practice_demo
./practice_demo
```

Ενδεικτικό αποτέλεσμα:

```text
Dot product: 32.00
Transpose:
1 4
2 5
3 6
```

## Μικρή άσκηση

Υπολόγισε πρώτα στο χαρτί το άθροισμα 1*4 + 2*5 + 3*6.

## Έλεγχοι

```sh
python -m unittest discover -s tests -v
```

Οι έλεγχοι μεταγλωττίζουν τον πραγματικό κώδικα και εκτελούν παραδείγματα και οριακές περιπτώσεις.
