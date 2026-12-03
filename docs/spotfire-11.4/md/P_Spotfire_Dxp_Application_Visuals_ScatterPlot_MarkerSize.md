# ScatterPlotMarkerSize Property

| ScatterPlotMarkerSize Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the size of the markers.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ScatterPlot Class](T_Spotfire_Dxp_Application_Visuals_ScatterPlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)