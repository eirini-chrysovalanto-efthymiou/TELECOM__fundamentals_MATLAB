# 04 · Πίνακες και strings

[Περιεχόμενα](../README.md) · [Κώδικας](../examples/04_arrays_strings.c)

## Έννοιες

Διάσχιση πίνακα, strlen, sizeof, snprintf και χαρακτήρας τερματισμού.

Το μήκος του array υπολογίζεται στο main, όπου υπάρχει ο πραγματικός πίνακας. Μέσα σε συνάρτηση μια παράμετρος πίνακα αντιμετωπίζεται ως δείκτης και δεν δίνει το ίδιο sizeof.

## Εκτέλεση

Από τον φάκελο `c-learning-path`:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -Werror examples/04_arrays_strings.c -lm -o practice_demo
./practice_demo
```

Ενδεικτικό αποτέλεσμα:

```text
Mean: 5.00
Label: Physics lab | name length: 7
```

## Μικρή άσκηση

Πρόσθεσε το 10 στον πίνακα. Ο νέος μέσος πρέπει να γίνει 6.

## Έλεγχοι

```sh
python -m unittest discover -s tests -v
```

Οι έλεγχοι μεταγλωττίζουν τον πραγματικό κώδικα και εκτελούν παραδείγματα και οριακές περιπτώσεις.
