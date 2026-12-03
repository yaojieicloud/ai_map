# FittingModelCollectionAddCurve Method (String)

| FittingModelCollectionAddCurve Method (String) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a curve. The curve is defined by the specified expression,

            for example "5.0*sin(x) + 2.5".Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ReferenceCurveFittingModel AddCurve( string expression )
```

##### Parameters
expressionType:SystemStringThe expression defining the curve.
##### Return Value
Type:[ReferenceCurveFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md)A[ReferenceCurveFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the expression isnull. |

## Examples

---
The following example shows how to add a curve.C#
```csharp
ScatterPlot plot = ...; ReferenceCurveFittingModel curve = plot.FittingModels.AddCurve("5.0 * sin([X]) + 2.5");
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddCurve Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)