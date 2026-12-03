# BoxPlotXJitter Property

| BoxPlotXJitter Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the amount of jittering in the x direction.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BoxPlot Class](T_Spotfire_Dxp_Application_Visuals_BoxPlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)