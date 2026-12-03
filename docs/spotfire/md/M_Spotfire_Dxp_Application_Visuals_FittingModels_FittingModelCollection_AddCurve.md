# FittingModelCollectionAddCurve Method (DataTable, String)

| FittingModelCollectionAddCurve Method (DataTable, String) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a curve. The curve is defined by the specified expression,

            for example "a + b*x", where a and b are columns in the specified data table.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ReferenceCurveFittingModel AddCurve( DataTable dataTable, string expression )
```

##### Parameters
dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table. May benull.expressionType:SystemStringThe expression defining the curve.
##### Return Value
Type:[ReferenceCurveFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md)A[ReferenceCurveFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the expression isnull. |

## Remarks

---
As of version 3.3, any columns to be used for labels and tooltips must be specified

            by the[DataTableDetailItemsExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel_DataTableDetailItemsExpression.md)property.
## Examples

---
The following example shows how to add a curve with an expression containing columns in another table.C#
```csharp
ScatterPlot plot = ...; DataTable dataTable = ...; ReferenceCurveFittingModel curve = plot.FittingModels.AddCurve(dataTable, "[a] + [b] * x");
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddCurve Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)