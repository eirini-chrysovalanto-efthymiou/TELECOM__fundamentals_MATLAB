# 03 · Power BI: εισαγωγή, μοντέλο και DAX

Τα αρχεία M και DAX είναι πηγαίος κώδικας εξάσκησης. Δεν έχουν εκτελεστεί εδώ σε Power BI Desktop και δεν αποτελούν έτοιμο `.pbix`.

## Εισαγωγή

1. Χρησιμοποίησε τα CSV του `examples/model` ή εκτέλεσε το ETL.
2. Στο Power Query δημιούργησε Blank Query με όνομα `DataFolder`. Στον Advanced Editor βάλε το περιεχόμενο του [DataFolder.pq](DataFolder.pq) και άλλαξε τη διαδρομή.
3. Δημιούργησε τέσσερα ακόμη queries με ακριβή ονόματα `DimCustomer`, `DimProduct`, `DimDate`, `FactSales`, αντιγράφοντας τον αντίστοιχο κώδικα `.pq`.
4. Έλεγξε ότι η `DimDate[Date]` έχει τύπο Date και τα κλειδιά Whole Number.
5. Δημιούργησε ενεργές σχέσεις **one-to-many**, με μονή κατεύθυνση φίλτρου από κάθε dimension προς το FactSales.

| Από | Προς |
| --- | --- |
| DimCustomer[CustomerID] | FactSales[CustomerID] |
| DimProduct[ProductID] | FactSales[ProductID] |
| DimDate[DateKey] | FactSales[DateKey] |

Σήμανε το DimDate ως date table με στήλη `Date`. Χρησιμοποίησε τα πεδία του DimDate στα χρονικά φίλτρα και όχι αυτόματες ιεραρχίες του fact. Δημιούργησε **ξεχωριστά** κάθε measure του [measures.dax](measures.dax), με τη σειρά που εμφανίζεται. Το αρχείο περιέχει ορισμούς measures, όχι ενιαίο query για επικόλληση σε query editor.

## Μία σελίδα report

- Τέσσερις κάρτες: Total Revenue, Orders, Units Sold, Average Order Value.
- Line chart: DimDate[YearMonth] και Total Revenue, με επιλογή Ιανουαρίου–Μαρτίου 2026.
- Bar chart: DimProduct[Category] και Total Revenue.
- Πίνακας: CustomerName, Orders, Total Revenue.
- Slicers: YearMonth και Category.

Χωρίς φίλτρα, οι κάρτες πρέπει να δείχνουν **114,30 EUR / 9 / 34 / 12,70 EUR**. Με Category=Home περιμένουμε 60,00 EUR. Για Φεβρουάριο περιμένουμε 46,50 EUR.

Το DATEADD απαιτεί σωστή ημερολογιακή διάσταση και κατάλληλο συνεχόμενο χρονικό context. Το Revenue MoM % είναι measure για τη χρονική ανάλυση, όχι τιμή που ερμηνεύεται ως συνολικό KPI σε οποιοδήποτε αυθαίρετο φίλτρο.

Επίσημη αναφορά: [Microsoft — DATEADD](https://learn.microsoft.com/en-us/dax/dateadd-function-dax).
