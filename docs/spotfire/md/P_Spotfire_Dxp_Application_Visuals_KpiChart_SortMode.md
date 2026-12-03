# KpiChartSortMode Property

| KpiChartSortMode Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the sort mode for the individual tiles for all KPIs in the[KpiChart](T_Spotfire_Dxp_Application_Visuals_KpiChart.md).Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[KpiChart Class](T_Spotfire_Dxp_Application_Visuals_KpiChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)