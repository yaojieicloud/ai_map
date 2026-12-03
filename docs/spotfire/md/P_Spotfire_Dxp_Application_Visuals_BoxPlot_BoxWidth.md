# BoxPlotBoxWidth Property

| BoxPlotBoxWidth Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the width of the boxes.

            Allowed values are in the range [0, 100].Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public float BoxWidth { get; set; }
```

##### Property Value
Type:SingleThe width of the bars as a percentage. Defaults to 80.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | The property was set to a value outside the valid range. |

## Remarks

---
The marker size is expressed relative to the width of a category on

            the x-axis. A value of 100 means it will occupy the full width.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BoxPlot Class](T_Spotfire_Dxp_Application_Visuals_BoxPlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)