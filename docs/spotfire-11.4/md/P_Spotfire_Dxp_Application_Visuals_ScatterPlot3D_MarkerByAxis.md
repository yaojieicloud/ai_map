# ScatterPlot3DMarkerByAxis Property

| ScatterPlot3DMarkerByAxis Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the axis that controls aggregation of markers.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public GroupByAxis MarkerByAxis { get; }
```

##### Property Value
Type:[GroupByAxis](T_Spotfire_Dxp_Application_Visuals_GroupByAxis.md)
## Remarks

---
If the expression on this axis is set to"<baserowid()>", the plot will

            not perform any aggregation and display a marker for every row in the

            data table the it is based on.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ScatterPlot3D Class](T_Spotfire_Dxp_Application_Visuals_ScatterPlot3D.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)