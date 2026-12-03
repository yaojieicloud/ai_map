# KpiChartSortMode Property

| KpiChartSortMode Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the sort mode for the individual tiles for all KPIs in the[KpiChart](T_Spotfire_Dxp_Application_Visuals_KpiChart.md).Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public KpiSortMode SortMode { get; set; }
```

##### Property Value
Type:[KpiSortMode](T_Spotfire_Dxp_Application_Visuals_KpiSortMode.md)
## Remarks

---
Note: The[HighestFirst](T_Spotfire_Dxp_Application_Visuals_KpiSortMode.md)and[LowestFirst](T_Spotfire_Dxp_Application_Visuals_KpiSortMode.md)modes 

            require the[KpiSortColumn](T_Spotfire_Dxp_Application_Visuals_KpiSortColumn.md)to be set consistently on all[KpiVisualization](T_Spotfire_Dxp_Application_Visuals_KpiVisualization.md)s

            in the KpiCollection.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[KpiChart Class](T_Spotfire_Dxp_Application_Visuals_KpiChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)