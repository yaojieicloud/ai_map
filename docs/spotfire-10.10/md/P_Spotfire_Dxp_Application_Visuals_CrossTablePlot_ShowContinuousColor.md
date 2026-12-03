# CrossTablePlotShowContinuousColor Property

| CrossTablePlotShowContinuousColor Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a value indicating whether to use continuous coloring for numeric cells.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CrossTablePlot Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)