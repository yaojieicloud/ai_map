# FittingModelCreateCurve Method

| FittingModelCreateCurve Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a new curve.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)