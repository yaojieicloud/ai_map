# FittingModelConfiguratorSetCurveExpressions Method

| FittingModelConfiguratorSetCurveExpressions Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the curve expressions, including begin and end expressions.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void SetCurveExpressions( ReferenceCurve curve, string expression, string beginExpression, string endExpression )
```

##### Parameters
curveType:[Spotfire.Dxp.Application.Visuals.FittingModelsReferenceCurve](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurve.md)The curve.expressionType:SystemStringThe expression defining the curve.beginExpressionType:SystemStringThe begin expression. Specifying the value where the reference curve should begin.endExpressionType:SystemStringThe end expression. Specifying the value where the reference curve should end.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thecurveisnull. |
| ArgumentNullException | Thrown if theexpression,beginExpressionorendExpressionisnull. |
| ArgumentException | Thrown if thecurveand this[FittingModelConfigurator](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)belong to different[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)instances. |

## Examples

---
The following example shows how to set the curve expression.C#
```csharp
FittingModelConfigurator configurator; configurator.SetCurveExpressions(curve, "5.0 * sin([X]) + 2.5", "10.0", "20.0");
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModelConfigurator Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)