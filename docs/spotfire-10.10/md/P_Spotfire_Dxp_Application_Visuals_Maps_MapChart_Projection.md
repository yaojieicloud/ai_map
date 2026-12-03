# MapChartProjection Property

| MapChartProjection Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the display projection for the map chart, ornullif this map chart is showing non-geographical data.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[MapChart Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChart.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)