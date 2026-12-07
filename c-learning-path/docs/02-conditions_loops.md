# 02 · Συνθήκες και βρόχοι

[Περιεχόμενα](../README.md) · [Κώδικας](../examples/02_conditions_loops.c)

## Έννοιες

if, for, while, do-while και υπόλοιπο διαίρεσης %.

Ο do-while εκτελεί το σώμα τουλάχιστον μία φορά. Γι’ αυτό ο μετρητής ψηφίων επιστρέφει 1 ακόμη και για το 0.

## Εκτέλεση

Από τον φάκελο `c-learning-path`:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -Werror examples/02_conditions_loops.c -lm -o practice_demo
./practice_demo
```

Ενδεικτικό αποτέλεσμα:

```text
Even sum: 30
```

## Μικρή άσκηση

Άλλαξε το άνω όριο από 10 σε 8. Το άθροισμα άρτιων πρέπει να γίνει 20.

## Έλεγχοι

```sh
python -m unittest discover -s tests -v
```

Οι έλεγχοι μεταγλωττίζουν τον πραγματικό κώδικα και εκτελούν παραδείγματα και οριακές περιπτώσεις.
