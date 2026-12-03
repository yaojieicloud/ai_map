# BoxPlotXJitter Property

| BoxPlotXJitter Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the amount of jittering in the x direction.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BoxPlot Class](T_Spotfire_Dxp_Application_Visuals_BoxPlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)