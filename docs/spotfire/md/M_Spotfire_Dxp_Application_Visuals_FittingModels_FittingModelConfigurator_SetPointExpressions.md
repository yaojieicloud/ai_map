# FittingModelConfiguratorSetPointExpressions Method

| FittingModelConfiguratorSetPointExpressions Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the point expressions.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelConfigurator Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)