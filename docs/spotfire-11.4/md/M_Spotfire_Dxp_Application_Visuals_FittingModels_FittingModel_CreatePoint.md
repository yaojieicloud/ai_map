# FittingModelCreatePoint Method

| FittingModelCreatePoint Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a new point.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)