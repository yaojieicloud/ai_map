# CrossTablePlotShowColumnSubtotals Property

| CrossTablePlotShowColumnSubtotals Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets or sets a value indicating whether to show column subtotals for all levels.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[CrossTablePlot Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)