# ColoringEvaluatePerColumn Property

| ColoringEvaluatePerColumn Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a value indicating whether this[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)should be evaluated per column.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Coloring Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)[ColoringEvaluatePerTrellis](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_EvaluatePerTrellis.md)