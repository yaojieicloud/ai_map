# ReferenceCurveWidth Property

| ReferenceCurveWidth Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the width of this reference curve.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ReferenceCurve Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurve.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)