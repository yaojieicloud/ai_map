# FittingModelCreatePoint Method

| FittingModelCreatePoint Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a new point.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)