# 02 · Star schema, Data Warehouse και OLAP

Το μοντέλο είναι ένα μικρό εκπαιδευτικό dimensional warehouse, χωρίς server ή προγραμματισμένη ενημέρωση.

```mermaid
erDiagram
    DimCustomer ||--o{ FactSales : filters
    DimProduct ||--o{ FactSales : filters
    DimDate ||--o{ FactSales : filters
```

| Διάσταση | Κλειδί | Περιγραφικά στοιχεία |
| --- | --- | --- |
| DimCustomer | CustomerID | CustomerName, City |
| DimProduct | ProductID | ProductName, Category, ListPriceCents |
| DimDate | DateKey | Date, Year, MonthNumber, YearMonth, Quarter |

Το FactSales περιέχει OrderID, ProductID, CustomerID, DateKey, Quantity, UnitPriceCents και RevenueCents. Η τιμή της συναλλαγής κρατιέται στο fact, ανεξάρτητα από την τρέχουσα τιμή προϊόντος.

**Grain:** μία γραμμή ανά προϊόν και πληρωμένη παραγγελία. Η παραγγελία 1001 έχει δύο γραμμές. Αν μετρήσουμε τις γραμμές αντί τα διαφορετικά OrderID, θα μετρήσουμε 10 αντί 9 παραγγελίες.

Για τις βασικές έννοιες OLAP, σκέψου:

- **Slice:** μόνο η κατηγορία Home.
- **Dice:** Home, συγκεκριμένοι πελάτες και πρώτο τρίμηνο.
- **Drill-down:** από έτος σε τρίμηνο, μήνα και ημέρα.
- **Roll-up:** από προϊόν σε κατηγορία ή από μήνα σε έτος.

Πρόκειται για ανάλυση πάνω στο star schema, όχι για εγκατεστημένο OLAP cube. Η συνεχόμενη ημερολογιακή διάσταση περιλαμβάνει πλήρη έτη, ώστε το εργαλείο BI να μπορεί να οργανώσει time intelligence.

Επίσημη αναφορά: [Microsoft — star schema guidance](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema).
