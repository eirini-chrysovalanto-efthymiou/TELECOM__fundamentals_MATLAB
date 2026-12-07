// Name this query DimCustomer. DataFolder is a separate text query.
let
    Source = Csv.Document(File.Contents(DataFolder & "/DimCustomer.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"CustomerID", Int64.Type}, {"CustomerName", type text}, {"City", type text}}, "en-US")
in
    Typed
