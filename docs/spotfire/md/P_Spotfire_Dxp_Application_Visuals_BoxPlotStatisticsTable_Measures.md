# BoxPlotStatisticsTableMeasures Property

| BoxPlotStatisticsTableMeasures Property | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets the measures in the table.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use BoxPlot.Statistics instead.")] public BoxPlotStatisticsTableMeasureCollection Measures { get; }
```

##### Property Value
Type:[BoxPlotStatisticsTableMeasureCollection](T_Spotfire_Dxp_Application_Visuals_BoxPlotStatisticsTable_MeasureCollection.md)The measures.
## Examples

---
This example snippet shows how to add a measure to the statistics table of a box plot.C#
```csharp
boxPlot.Table.Measures.Add("Median");
```

## Version Information

---

##### 
Supported in: 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6
## See Also

---

##### Reference
[BoxPlotStatisticsTable Class](T_Spotfire_Dxp_Application_Visuals_BoxPlotStatisticsTable.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)