# TableSortInfoCollectionTryGetSortInfo Method

| TableSortInfoCollectionTryGetSortInfo Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the sort info corresponding to a given data column if it exists.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableSortInfoCollection Class](T_Spotfire_Dxp_Application_Visuals_TableSortInfoCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)