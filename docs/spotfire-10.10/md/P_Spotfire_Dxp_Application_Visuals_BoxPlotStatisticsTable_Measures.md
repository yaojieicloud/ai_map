# BoxPlotStatisticsTableMeasures Property

| BoxPlotStatisticsTableMeasures Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the measures in the table.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public BoxPlotStatisticsTableMeasureCollection Measures { get; }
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[BoxPlotStatisticsTable Class](T_Spotfire_Dxp_Application_Visuals_BoxPlotStatisticsTable.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)