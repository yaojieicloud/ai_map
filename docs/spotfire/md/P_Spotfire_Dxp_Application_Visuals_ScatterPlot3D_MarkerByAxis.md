# ScatterPlot3DMarkerByAxis Property

| ScatterPlot3DMarkerByAxis Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the axis that controls aggregation of markers.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScatterPlot3D Class](T_Spotfire_Dxp_Application_Visuals_ScatterPlot3D.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)