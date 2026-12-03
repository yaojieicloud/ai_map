# BarChartSortedBars Property

| BarChartSortedBars Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a value indicating whether or not the bars 

            in this plot are sorted.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
This property applies only when the x axis is categorical. A continuous axis cannot be sorted.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BarChart Class](T_Spotfire_Dxp_Application_Visuals_BarChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)