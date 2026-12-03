# TableSortInfoCollectionTryGetSortInfo Method

| TableSortInfoCollectionTryGetSortInfo Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the sort info corresponding to a given data column if it exists.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetSortInfo( DataColumn dataColumn, out TableSortInfo sortInfo )
```

##### Parameters
dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The data column to look for.sortInfoType:[Spotfire.Dxp.Application.VisualsTableSortInfo](T_Spotfire_Dxp_Application_Visuals_TableSortInfo.md)Contains info about how a given column is sorted if it is sorted.
##### Return Value
Type:BooleanTrueif thedataColumnwas present in the collection,falseotherwise.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TableSortInfoCollection Class](T_Spotfire_Dxp_Application_Visuals_TableSortInfoCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)