// Name this query DimProduct. DataFolder is a separate text query.
let
    Source = Csv.Document(File.Contents(DataFolder & "/DimProduct.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"ProductID", Int64.Type}, {"ProductName", type text}, {"Category", type text}, {"ListPriceCents", Int64.Type}}, "en-US")
in
    Typed
