// Name this query FactSales. DataFolder is a separate text query.
let
    Source = Csv.Document(File.Contents(DataFolder & "/FactSales.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"OrderID", Int64.Type}, {"ProductID", Int64.Type}, {"CustomerID", Int64.Type}, {"DateKey", Int64.Type}, {"Quantity", Int64.Type}, {"UnitPriceCents", Int64.Type}, {"RevenueCents", Int64.Type}}, "en-US")
in
    Typed
