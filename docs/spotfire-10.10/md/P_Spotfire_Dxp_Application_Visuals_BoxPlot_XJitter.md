# BoxPlotXJitter Property

| BoxPlotXJitter Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the amount of jittering in the x direction.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public double XJitter { get; set; }
```

##### Property Value
Type:DoubleThe value of the jittering in the x direction.

            Valid values are in the range [0, 0.5].
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Throw if the property is set to a value outside the valid range. |

## Remarks

---
Jittering is applied to outer values only. It does not affect the boxes.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[BoxPlot Class](T_Spotfire_Dxp_Application_Visuals_BoxPlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)