# FittingModelCreatePoint Method

| FittingModelCreatePoint Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a new point.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected ReferencePoint CreatePoint( string name, string displayName, string xExpression, string yExpression )
```

##### Parameters
nameType:SystemStringThe name.displayNameType:SystemStringThe display name.xExpressionType:SystemStringThe x expression.yExpressionType:SystemStringThe y expression.
##### Return Value
Type:[ReferencePoint](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferencePoint.md)The new point.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if called anywhere but in the constructor of an inheriting class. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)