// Name this query DimDate. DataFolder is a separate text query.
let
    Source = Csv.Document(File.Contents(DataFolder & "/DimDate.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"DateKey", Int64.Type}, {"Date", type date}, {"Year", Int64.Type}, {"MonthNumber", Int64.Type}, {"YearMonth", type text}, {"Quarter", Int64.Type}}, "en-US")
in
    Typed
