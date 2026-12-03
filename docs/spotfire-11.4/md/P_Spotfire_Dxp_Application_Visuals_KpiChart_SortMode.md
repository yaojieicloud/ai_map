# KpiChartSortMode Property

| KpiChartSortMode Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the sort mode for the individual tiles for all KPIs in the[KpiChart](T_Spotfire_Dxp_Application_Visuals_KpiChart.md).Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[KpiChart Class](T_Spotfire_Dxp_Application_Visuals_KpiChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)