# TableSortInfoCollectionAdd Method

| TableSortInfoCollectionAdd Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a column that will be used to sort the table plot after.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Add( DataColumn dataColumn, TablePlotColumnSortMode sortMode )
```

##### Parameters
dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The data column to sort by.sortModeType:[Spotfire.Dxp.Application.VisualsTablePlotColumnSortMode](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnSortMode.md)Determines how to sort
## Remarks

---
The order of the columns in the collection determines the order in which they influence the sort.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TableSortInfoCollection Class](T_Spotfire_Dxp_Application_Visuals_TableSortInfoCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)