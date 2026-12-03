# TableColumnCollectionTryGetTableColumn Method (VirtualColumn, TableColumn)

| TableColumnCollectionTryGetTableColumn Method (VirtualColumn, TableColumn) | Spotfire 15.1 API Reference |
| --- | --- |
Gets the table column for a given virtual column provided it is present in the collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_TableColumnCollection.md)TryGetTableColumn Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)