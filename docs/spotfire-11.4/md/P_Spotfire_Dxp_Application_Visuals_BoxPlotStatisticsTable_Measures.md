# BoxPlotStatisticsTableMeasures Property

| BoxPlotStatisticsTableMeasures Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the measures in the table.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BoxPlotStatisticsTable Class](T_Spotfire_Dxp_Application_Visuals_BoxPlotStatisticsTable.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)