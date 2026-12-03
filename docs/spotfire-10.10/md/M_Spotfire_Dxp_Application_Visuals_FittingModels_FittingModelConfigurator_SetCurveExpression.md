# FittingModelConfiguratorSetCurveExpression Method

| FittingModelConfiguratorSetCurveExpression Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the curve expression.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SetCurveExpression( ReferenceCurve curve, string expression )
```

##### Parameters
curveType:[Spotfire.Dxp.Application.Visuals.FittingModelsReferenceCurve](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurve.md)The curve.expressionType:SystemStringThe expression defining the curve.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thecurveisnull. |
| ArgumentNullException | Thrown if theexpressionisnull. |
| ArgumentException | Thrown if thecurveand this[FittingModelConfigurator](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)belong to different[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)instances. |

## Examples

---
The following example shows how to set the curve expression.C#
```csharp
FittingModelConfigurator configurator; configurator.SetCurveExpression(curve, "5.0 * sin([X]) + 2.5");
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelConfigurator Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)