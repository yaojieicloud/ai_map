# CrossTablePlotShowColumnSubtotals Property

| CrossTablePlotShowColumnSubtotals Property | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets or sets a value indicating whether to show column subtotals for all levels.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[CrossTablePlot Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)