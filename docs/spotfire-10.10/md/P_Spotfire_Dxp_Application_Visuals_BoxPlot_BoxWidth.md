# BoxPlotBoxWidth Property

| BoxPlotBoxWidth Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the width of the boxes.

            Allowed values are in the range [0, 100].Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[BoxPlot Class](T_Spotfire_Dxp_Application_Visuals_BoxPlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)