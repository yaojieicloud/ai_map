# ReferenceCurveWidth Property

| ReferenceCurveWidth Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the width of this reference curve.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public int Width { get; set; }
```

##### Property Value
Type:Int32A value between 1 and 10 indicating the thickness of this reference curve.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the supplied value is less than 1 or greater than 10. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ReferenceCurve Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurve.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)