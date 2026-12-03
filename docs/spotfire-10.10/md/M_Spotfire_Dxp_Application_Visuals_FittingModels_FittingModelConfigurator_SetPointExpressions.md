# FittingModelConfiguratorSetPointExpressions Method

| FittingModelConfiguratorSetPointExpressions Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the point expressions.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SetPointExpressions( ReferencePoint point, string xExpression, string yExpression )
```

##### Parameters
pointType:[Spotfire.Dxp.Application.Visuals.FittingModelsReferencePoint](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferencePoint.md)The ReferencePoint on which to set the expressions.xExpressionType:SystemStringAn expression that evaluates to the x coordinate of the point.yExpressionType:SystemStringAn expression that evaluates to the y coordinate of the point.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thepointisnull. |
| ArgumentNullException | Thrown if thexExpressionisnull. |
| ArgumentNullException | Thrown if theyExpressionisnull. |
| ArgumentException | Thrown if thepointand this[FittingModelConfigurator](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)belong to different[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)instances. |

## Examples

---
The following example shows how to set the point expressions.

            The point will be located at x = 5 and y = 10.C#
```csharp
FittingModelConfigurator configurator; configurator.SetPointExpressions(point, "5.0", "10.0");
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelConfigurator Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)