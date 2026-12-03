# ReferenceCurveWidth Property

| ReferenceCurveWidth Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the width of this reference curve.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ReferenceCurve Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurve.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)