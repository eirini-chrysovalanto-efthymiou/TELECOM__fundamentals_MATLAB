PRAGMA foreign_keys = ON;
CREATE TABLE DimCustomer (CustomerID INTEGER PRIMARY KEY, CustomerName TEXT NOT NULL, City TEXT);
CREATE TABLE DimProduct (ProductID INTEGER PRIMARY KEY, ProductName TEXT NOT NULL,
                         Category TEXT NOT NULL, ListPriceCents INTEGER NOT NULL);
CREATE TABLE DimDate (DateKey INTEGER PRIMARY KEY, Date TEXT NOT NULL UNIQUE,
                      Year INTEGER NOT NULL, MonthNumber INTEGER NOT NULL,
                      YearMonth TEXT NOT NULL, Quarter INTEGER NOT NULL);
CREATE TABLE FactSales (
    OrderID INTEGER NOT NULL,
    ProductID INTEGER NOT NULL REFERENCES DimProduct(ProductID),
    CustomerID INTEGER NOT NULL REFERENCES DimCustomer(CustomerID),
    DateKey INTEGER NOT NULL REFERENCES DimDate(DateKey),
    Quantity INTEGER NOT NULL CHECK(Quantity > 0),
    UnitPriceCents INTEGER NOT NULL CHECK(UnitPriceCents >= 0),
    RevenueCents INTEGER NOT NULL CHECK(RevenueCents = Quantity * UnitPriceCents),
    PRIMARY KEY (OrderID, ProductID)
);
CREATE INDEX fact_sales_date ON FactSales(DateKey);
