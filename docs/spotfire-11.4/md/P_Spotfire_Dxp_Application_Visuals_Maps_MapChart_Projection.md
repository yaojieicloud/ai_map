# MapChartProjection Property

| MapChartProjection Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the display projection for the map chart, ornullif this map chart is showing non-geographical data.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[MapChart Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChart.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)