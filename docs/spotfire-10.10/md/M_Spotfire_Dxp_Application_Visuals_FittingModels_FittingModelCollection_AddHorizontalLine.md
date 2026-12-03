# FittingModelCollectionAddHorizontalLine Method (DataTable, String)

| FittingModelCollectionAddHorizontalLine Method (DataTable, String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a horizontal reference line. The position of the line is defined by the expression,

            for example "Avg(y)". The expression is evaluated using the columns in the specified data table.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ReferenceLineFittingModel AddHorizontalLine( DataTable dataTable, string expression )
```

##### Parameters
dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table. May benull.expressionType:SystemStringThe expression defining the position of the line.
##### Return Value
Type:[ReferenceLineFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel.md)A[ReferenceLineFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the expression isnull. |

## Remarks

---
As of version 3.3, any columns to be used for labels and tooltips must be specified

            by the[DataTableDetailItemsExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel_DataTableDetailItemsExpression.md)property.
## Examples

---
The following example shows how to add horizontal lines at values found in a table.C#
```csharp
ScatterPlot plot = ...; DataTable dataTable = ...; ReferenceLineFittingModel horizontal = plot.FittingModels.AddHorizontalLine(dataTable, "[Value]");
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddHorizontalLine Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)