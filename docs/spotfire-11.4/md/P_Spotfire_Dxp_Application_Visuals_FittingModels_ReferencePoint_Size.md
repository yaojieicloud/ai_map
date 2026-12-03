# ReferencePointSize Property

| ReferencePointSize Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the size of this reference point.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ReferencePoint Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferencePoint.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)