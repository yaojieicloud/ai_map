# ScatterPlotMarkerClass Property

| ScatterPlotMarkerClass Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the class type of the markers in this scatter plot.

            Using this property the markers can be switched between simple 

            markers, tiled markers and separate charts (for example pie charts).Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public MarkerClass MarkerClass { get; set; }
```

##### Property Value
Type:[MarkerClass](T_Spotfire_Dxp_Application_Visuals_MarkerClass.md)The class for the markers in this plot.

            Defaults to[Simple](T_Spotfire_Dxp_Application_Visuals_MarkerClass.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | if set to a value that is not member of theMarkerClassenumeration. |

## Remarks

---
When set to[Tile](T_Spotfire_Dxp_Application_Visuals_MarkerClass.md)the[ShapeAxis](P_Spotfire_Dxp_Application_Visuals_ScatterPlot_ShapeAxis.md)and the[SizeAxis](P_Spotfire_Dxp_Application_Visuals_ScatterPlot_SizeAxis.md)will be ignored.

            When set to[Chart](T_Spotfire_Dxp_Application_Visuals_MarkerClass.md)the[ShapeAxis](P_Spotfire_Dxp_Application_Visuals_ScatterPlot_ShapeAxis.md)will be ignored.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScatterPlot Class](T_Spotfire_Dxp_Application_Visuals_ScatterPlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)