# BarChartSortBy Property

| BarChartSortBy Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)that identifies the segment of the bars to sort the X axis by.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public CategoryKey SortBy { get; set; }
```

##### Property Value
Type:[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)
## Remarks

---
The default value of this property is an empty category key, which means sorting will be based on the

            entire bars and not just one of the bar segments.

            This property applies only when[SortedBars](P_Spotfire_Dxp_Application_Visuals_BarChart_SortedBars.md)is set totrue.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[BarChart Class](T_Spotfire_Dxp_Application_Visuals_BarChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)