# FittingModelConfiguratorSetPointExpressions Method

| FittingModelConfiguratorSetPointExpressions Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the point expressions.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModelConfigurator Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)