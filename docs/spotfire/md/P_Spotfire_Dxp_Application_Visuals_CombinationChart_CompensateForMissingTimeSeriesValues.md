# CombinationChartCompensateForMissingTimeSeriesValues Property

| CombinationChartCompensateForMissingTimeSeriesValues Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether the visualization should inject empty values for missing time series data.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool CompensateForMissingTimeSeriesValues { get; set; }
```

##### Property Value
Type:Boolean
## Remarks

---
When this flag is set to true, empty values will be injected into time series data prior to aggregation.
The data is considered to be a time series if any of the expressions used on the visualization's axes use the BinByDateTime method, or any time part methods such as Year, Quarter, DayOfWeek etc.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CombinationChart Class](T_Spotfire_Dxp_Application_Visuals_CombinationChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)