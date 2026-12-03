# FittingModelCollectionAddColumnValuesLine Method

| FittingModelCollectionAddColumnValuesLine Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a line or multiline. The points of the line are defined from the values of a pair of columns.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ColumnValuesLine AddColumnValuesLine( DataTable dataTable, DataColumn xValuesColumn, DataColumn yValuesColumn )
```

##### Parameters
dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table containing the columnsxValuesColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)A column containing the x-values.yValuesColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)A column containing the y-values.
##### Return Value
Type:[ColumnValuesLine](T_Spotfire_Dxp_Application_Visuals_FittingModels_ColumnValuesLine.md)A[ColumnValuesLine](T_Spotfire_Dxp_Application_Visuals_FittingModels_ColumnValuesLine.md)fitting model.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if any of the arguments arenull. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)