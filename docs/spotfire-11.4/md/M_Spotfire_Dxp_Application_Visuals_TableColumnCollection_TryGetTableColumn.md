# TableColumnCollectionTryGetTableColumn Method (DataColumn, TableColumn)

| TableColumnCollectionTryGetTableColumn Method (DataColumn, TableColumn) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the table column for a given data column provided it is present in the collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetTableColumn( DataColumn dataColumn, out TableColumn tableColumn )
```

##### Parameters
dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The data column to get a table column for.tableColumnType:[Spotfire.Dxp.Application.VisualsTableColumn](T_Spotfire_Dxp_Application_Visuals_TableColumn.md)If successful returns the table column for the data column.
##### Return Value
Type:BooleanTrueif the data column was present in the collection,falseotherwise.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_TableColumnCollection.md)TryGetTableColumn Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)