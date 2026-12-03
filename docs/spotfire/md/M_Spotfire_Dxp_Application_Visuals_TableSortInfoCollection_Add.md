# TableSortInfoCollectionAdd Method

| TableSortInfoCollectionAdd Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a column that will be used to sort the table plot after.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TableSortInfoCollection Class](T_Spotfire_Dxp_Application_Visuals_TableSortInfoCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)