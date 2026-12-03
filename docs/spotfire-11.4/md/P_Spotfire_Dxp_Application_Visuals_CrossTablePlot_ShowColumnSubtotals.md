# CrossTablePlotShowColumnSubtotals Property

| CrossTablePlotShowColumnSubtotals Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets or sets a value indicating whether to show column subtotals for all levels.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use the property ColumnSubtotals to handle column subtotals.")] public bool ShowColumnSubtotals { get; set; }
```

##### Property Value
Type:Booleantrueif all subtotals are visible; in all other cases,false.
## Remarks

---
If the property is set to false, subtotals will be hidden for ALL levels. 

            The property will return false if subtotals is hidden for ANY level.

            Obsoleted in the 3.3.0 API.
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[CrossTablePlot Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)