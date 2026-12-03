# FittingModelCreateCurve Method

| FittingModelCreateCurve Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a new curve.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected ReferenceCurve CreateCurve( string curveName, string displayName, string expression )
```

##### Parameters
curveNameType:SystemStringThe name of the curve.displayNameType:SystemStringThe display name.expressionType:SystemStringThe expression.
##### Return Value
Type:[ReferenceCurve](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurve.md)The new curve.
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