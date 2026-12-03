# ReferencePointSize Property

| ReferencePointSize Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the size of this reference point.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public float Size { get; set; }
```

##### Property Value
Type:SingleA value between 0 and 100 indicating the relative size of this reference point.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the supplied value is less than 0 or greater than 100. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ReferencePoint Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferencePoint.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)