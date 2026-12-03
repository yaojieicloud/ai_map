# MapChartProjection Property

| MapChartProjection Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the display projection for the map chart, or[None](F_Spotfire_Dxp_Application_Visuals_Maps_Projection_None.md)if this map chart is showing non-geographical data.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Projection Projection { get; set; }
```

##### Property Value
Type:[Projection](T_Spotfire_Dxp_Application_Visuals_Maps_Projection.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotSupportedException | Thrown if the specified projection is unsupported, currently Web Mercator is supported. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[MapChart Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChart.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)