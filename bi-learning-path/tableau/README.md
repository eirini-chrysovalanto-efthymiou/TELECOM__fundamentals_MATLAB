# 04 · Tableau: μοντέλο και σχέδιο dashboard

Αυτός ο φάκελος περιέχει δεδομένα, calculated fields και οδηγίες κατασκευής. Δεν περιλαμβάνει native workbook `.twb/.twbx` και δεν έχει εκτελεστεί έλεγχος μέσα στο Tableau.

## Μοντέλο

Φόρτωσε το FactSales.csv από το `examples/model` και πρόσθεσε **logical relationships** προς DimCustomer, DimProduct και DimDate στα αντίστοιχα κλειδιά. Έλεγξε ότι οι τύποι των κλειδιών συμφωνούν. Κράτησε ένα row ανά dimension key· η δημιουργία physical joins με διπλά κλειδιά μπορεί να φουσκώσει τα ποσά.

Μετέτρεψε τη στήλη `DimDate.Date` σε Date και δημιούργησε τα [calculated fields](calculated-fields.md).

## Worksheets

| Worksheet | Ρύθμιση | Έλεγχος |
| --- | --- | --- |
| Revenue KPI | SUM(Revenue EUR) σε Text | 114,30 EUR |
| Orders KPI | COUNTD(OrderID) σε Text | 9 |
| Monthly Revenue | Month of Date χρονολογικά, SUM(Revenue EUR) | 21,00 / 46,50 / 46,80 EUR |
| Revenue by Category | Category σε Rows, SUM(Revenue EUR) σε Columns | Home 60,00 / Stationery 54,30 EUR |
| Customer Revenue | CustomerName και SUM(Revenue EUR) | Dana 38,00 EUR πρώτη |

Σύνθεσε μία σελίδα dashboard με κάρτες στην κορυφή, γραμμή μηνιαίας εξέλιξης, κατηγορίες και πίνακα πελατών. Πρόσθεσε φίλτρα ημερομηνίας/κατηγορίας που εφαρμόζονται στα σχετικά worksheets. Απόκρυψε ή εξήγησε NULLs αντί να τα βαφτίσεις αυτόματα μηδενικά.

Επίσημη αναφορά: [Tableau — relationships](https://help.tableau.com/current/pro/desktop/en-us/relate_tables.htm).
