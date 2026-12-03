# ProbitPlotMarkerSize Property

| ProbitPlotMarkerSize Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the size of the markers.Namespace:[Spotfire.Dxp.Application.Visuals.Distributions](N_Spotfire_Dxp_Application_Visuals_Distributions.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public float MarkerSize { get; set; }
```

##### Property Value
Type:SingleThe size of the markers. The valid range for the value of this 

            property is [0, 100]. Defaults to 3.5.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | if this property is set to a value outside the valid range. |

## Remarks

---
The size is expressed in percent of the height or width of the plot. 

            A value of 100 means that a marker will occupy the full height or 

            width of the plot (whichever is smallest).
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[ProbitPlot Class](T_Spotfire_Dxp_Application_Visuals_Distributions_ProbitPlot.md)[Spotfire.Dxp.Application.Visuals.Distributions Namespace](N_Spotfire_Dxp_Application_Visuals_Distributions.md)