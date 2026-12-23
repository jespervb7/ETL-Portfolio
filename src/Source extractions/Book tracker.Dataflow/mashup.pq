[DefaultOutputDestinationSettings = [DestinationDefinition = [Kind = "Reference", QueryName = "DefaultDestination", IsNewTarget = true], UpdateMethod = [Kind = "Replace"], DestinationTypeSettings = [Kind = "Table"]], StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[BindToDefaultDestination = true]
shared #"Reading log" = let
  Source = GoogleSheets.Contents("https://docs.google.com/spreadsheets/d/1gOuRbYrLzW8HkroB7JAmXcfhqu1mkVU-RgtswyxTtcI/edit?gid=0#gid=0"),
  #"Navigation 1" = Source{[name = "Reading log", ItemKind = "Table"]}[Data],
  #"Promoted headers" = Table.PromoteHeaders(#"Navigation 1", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"date_id", type date}, {"start_time", type time}, {"end_time", type time}, {"book_id", type text}, {"page_started", Int64.Type}, {"page_ended", Int64.Type}, {"pages_read", Int64.Type}, {"duration", type time}})
in
  #"Changed column type";
[BindToDefaultDestination = true]
shared Books = let
  Source = GoogleSheets.Contents("https://docs.google.com/spreadsheets/d/1gOuRbYrLzW8HkroB7JAmXcfhqu1mkVU-RgtswyxTtcI/edit?gid=0#gid=0"),
  #"Navigation 1" = Source{[name = "Books", ItemKind = "Table"]}[Data],
  #"Promoted headers" = Table.PromoteHeaders(#"Navigation 1", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"book_id", type text}, {"book_title", type text}, {"author_id", type text}, {"ibsn13", Int64.Type}, {"genre", type text}, {"total_pages", Int64.Type}, {"started_reading", type date}, {"finished_reading", type date}, {"series_name", type text}, {"book_image", type text}, {"reading_status", type text}, {"is_series", type logical}}),
  #"Filtered rows" = Table.SelectRows(#"Changed column type", each ([book_id] <> ""))
in
  #"Filtered rows";
[BindToDefaultDestination = true]
shared Author = let
  Source = GoogleSheets.Contents("https://docs.google.com/spreadsheets/d/1gOuRbYrLzW8HkroB7JAmXcfhqu1mkVU-RgtswyxTtcI/edit?gid=0#gid=0"),
  #"Navigation 1" = Source{[name = "Author", ItemKind = "Table"]}[Data],
  #"Promoted headers" = Table.PromoteHeaders(#"Navigation 1", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"author_id", type text}, {"name", type text}, {"nationality", type text}})
in
  #"Changed column type";
shared DefaultDestination = let
  Source = Lakehouse.Contents([CreateNavigationProperties = false, EnableFolding = false, HierarchicalNavigation = true]),
  Navigation = Source{[workspaceId = "15e16e7e-2eb9-497f-af64-559ca7ee3b52"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "a2c266c0-fd5d-425f-b295-659206dd3526"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "BookTracker", ItemKind = "Schema"]}[Data]
in
  #"Navigation 2";
