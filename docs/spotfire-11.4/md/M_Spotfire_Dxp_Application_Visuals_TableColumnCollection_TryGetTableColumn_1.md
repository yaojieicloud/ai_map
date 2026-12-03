# TableColumnCollectionTryGetTableColumn Method (VirtualColumn, TableColumn)

| TableColumnCollectionTryGetTableColumn Method (VirtualColumn, TableColumn) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the table column for a given virtual column provided it is present in the collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetTableColumn( VirtualColumn virtualColumn, out TableColumn tableColumn )
```

##### Parameters
virtualColumnType:[Spotfire.Dxp.Data.VirtualColumnsVirtualColumn](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumn.md)The virtual column to get a table column for.tableColumnType:[Spotfire.Dxp.Application.VisualsTableColumn](T_Spotfire_Dxp_Application_Visuals_TableColumn.md)If successful returns the table column for the data column.
##### Return Value
Type:BooleanTrueif the virtual column was present in the collection,falseotherwise.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_TableColumnCollection.md)TryGetTableColumn Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)