# TableSortInfoCollectionAdd Method

| TableSortInfoCollectionAdd Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a column that will be used to sort the table plot after.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableSortInfoCollection Class](T_Spotfire_Dxp_Application_Visuals_TableSortInfoCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)