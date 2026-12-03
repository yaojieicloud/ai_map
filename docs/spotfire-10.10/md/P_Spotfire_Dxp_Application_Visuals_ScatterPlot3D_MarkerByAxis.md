# ScatterPlot3DMarkerByAxis Property

| ScatterPlot3DMarkerByAxis Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the axis that controls aggregation of markers.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScatterPlot3D Class](T_Spotfire_Dxp_Application_Visuals_ScatterPlot3D.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)