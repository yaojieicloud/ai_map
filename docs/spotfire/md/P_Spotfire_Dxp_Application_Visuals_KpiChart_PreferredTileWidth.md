# KpiChartPreferredTileWidth Property

| KpiChartPreferredTileWidth Property | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets or sets the preferred width of a KPI tile in pixels, at the default font size. The actual width will scale with the font size. When filling up the[KpiChart](T_Spotfire_Dxp_Application_Visuals_KpiChart.md)with KPI tiles, no tile will be less than this size (given that the width of the[KpiChart](T_Spotfire_Dxp_Application_Visuals_KpiChart.md)is not smaller than this size). In addition, the KPI tiles will not be larger than twice this size.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use PreferredRelativeTileWidth instead.")] public int PreferredTileWidth { get; set; }
```

##### Property Value
Type:Int32
## Version Information

---

##### 
Supported in: 12.5, 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0
## See Also

---

##### Reference
[KpiChart Class](T_Spotfire_Dxp_Application_Visuals_KpiChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)