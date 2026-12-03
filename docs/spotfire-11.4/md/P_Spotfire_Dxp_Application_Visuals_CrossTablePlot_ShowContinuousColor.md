# CrossTablePlotShowContinuousColor Property

| CrossTablePlotShowContinuousColor Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a value indicating whether to use continuous coloring for numeric cells.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CrossTablePlot Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)