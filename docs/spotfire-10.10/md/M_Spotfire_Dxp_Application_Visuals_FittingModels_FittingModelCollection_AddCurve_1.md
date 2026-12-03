# FittingModelCollectionAddCurve Method (String)

| FittingModelCollectionAddCurve Method (String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a curve. The curve is defined by the specified expression,

            for example "5.0*sin(x) + 2.5".Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddCurve Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)