# Calculated fields για Tableau

Δημιούργησε τα παρακάτω πεδία ξεχωριστά, αφού φορτώσεις το FactSales και τις σχέσεις του μοντέλου. Οι υπολογισμοί χρειάζονται έλεγχο στο Tableau· οι αναμενόμενοι αριθμοί προέρχονται από το SQLite reference model.

## Revenue EUR — row-level

```text
[RevenueCents] / 100.0
```

## Orders — aggregate

```text
COUNTD([OrderID])
```

## Average Order Value — aggregate

```text
IF COUNTD([OrderID]) > 0 THEN
    SUM([Revenue EUR]) / COUNTD([OrderID])
END
```

## Revenue MoM % — table calculation

```text
IF LOOKUP(SUM([Revenue EUR]), -1) != 0 THEN
    (SUM([Revenue EUR]) - LOOKUP(SUM([Revenue EUR]), -1))
    / ABS(LOOKUP(SUM([Revenue EUR]), -1))
END
```

Ρύθμισε Compute Using στον χρονολογικά ταξινομημένο μήνα. Το LOOKUP αναφέρεται στην προηγούμενη ορατή γραμμή· αν λείπει μήνας, συμπλήρωσε το ημερολόγιο/την προβολή πριν ερμηνεύσεις το αποτέλεσμα ως μήνα προς μήνα. Ο πρώτος μήνας δεν έχει προηγούμενο και εμφανίζει NULL.

## Revenue YTD — table calculation

```text
RUNNING_SUM(SUM([Revenue EUR]))
```

Ρύθμισε τη συσσώρευση κατά μήνα και επανεκκίνηση ανά έτος. Με τις τρεις πρώτες περιόδους του demo περιμένουμε 21,00, 67,50 και 114,30 EUR.
