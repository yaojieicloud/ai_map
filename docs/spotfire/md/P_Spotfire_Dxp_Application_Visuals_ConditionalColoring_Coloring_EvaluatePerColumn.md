# ColoringEvaluatePerColumn Property

| ColoringEvaluatePerColumn Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether this[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)should be evaluated per column.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool EvaluatePerColumn { get; set; }
```

##### Property Value
Type:Booleantrueif evaluated per column; otherwise,false.
## Remarks

---
This setting will only affect the color assignment when the Coloring is applied to more than one column,

            which is only possible in[CrossTablePlot](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md),[TablePlot](T_Spotfire_Dxp_Application_Visuals_TablePlot.md)and[HeatMap](T_Spotfire_Dxp_Application_Visuals_HeatMap.md).

            When set to true, each column the Coloring is applied to is treated as an individual subset, meaning that 

            statistical calculations will be calculated individually for each column (i.e. each column will have their 

            own min and max value).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Coloring Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)[ColoringEvaluatePerTrellis](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_EvaluatePerTrellis.md)