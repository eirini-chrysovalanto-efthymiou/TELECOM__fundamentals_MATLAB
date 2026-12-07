SELECT SUM(RevenueCents) / 100.0 AS TotalRevenueEUR,
       COUNT(DISTINCT OrderID) AS Orders,
       SUM(Quantity) AS Units,
       COUNT(DISTINCT CustomerID) AS PayingCustomers,
       SUM(RevenueCents) / 100.0 / COUNT(DISTINCT OrderID) AS AverageOrderEUR
FROM FactSales;
