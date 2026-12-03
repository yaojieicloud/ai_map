# FittingModelCollectionAddColumnValuesLine Method

| FittingModelCollectionAddColumnValuesLine Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a line or multiline. The points of the line are defined from the values of a pair of columns.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)