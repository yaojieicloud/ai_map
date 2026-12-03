# BarChartSortedBars Property

| BarChartSortedBars Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether the bars in this plot are sorted.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool SortedBars { get; set; }
```

##### Property Value
Type:Booleantrueif bars are sorted; otherwise,false.

            Defaults tofalse.
## Remarks

---
This property applies only when the X axis is categorical. A continuous axis cannot be sorted.

            The sorting can be further controlled by the[SortBy](P_Spotfire_Dxp_Application_Visuals_BarChart_SortBy.md)property.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BarChart Class](T_Spotfire_Dxp_Application_Visuals_BarChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)