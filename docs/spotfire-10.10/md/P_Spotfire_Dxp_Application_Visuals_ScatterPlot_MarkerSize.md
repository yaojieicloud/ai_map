# ScatterPlotMarkerSize Property

| ScatterPlotMarkerSize Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the size of the markers.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScatterPlot Class](T_Spotfire_Dxp_Application_Visuals_ScatterPlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)