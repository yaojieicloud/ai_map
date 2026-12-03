# WaterfallChartBarWidth Property

| WaterfallChartBarWidth Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the width of the bars.

            Allowed values are in the range [0, 100].Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public float BarWidth { get; set; }
```

##### Property Value
Type:SingleThe width of the bars as a percentage. Defaults to 80.
## Remarks

---
A value of 100 means the bar will occupy the full width of a category.

            A value of 0 will cause the bars will have a minimum width.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WaterfallChart Class](T_Spotfire_Dxp_Application_Visuals_WaterfallChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)