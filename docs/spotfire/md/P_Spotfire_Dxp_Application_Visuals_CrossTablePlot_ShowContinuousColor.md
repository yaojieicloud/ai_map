# CrossTablePlotShowContinuousColor Property

| CrossTablePlotShowContinuousColor Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether to use continuous coloring for numeric cells.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool ShowContinuousColor { get; set; }
```

##### Property Value
Type:Booleantrueif using continuous coloring for numeric cells; otherwise,false.
## Remarks

---
In versions prior to 3.1 this property can be used to toggle the coloring on and off. From version 3.1 this

            property will configure the color rules found in theDefaultNumericReferenceproperty to include or exclude a[ContinuousColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ContinuousColorRule.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CrossTablePlot Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)