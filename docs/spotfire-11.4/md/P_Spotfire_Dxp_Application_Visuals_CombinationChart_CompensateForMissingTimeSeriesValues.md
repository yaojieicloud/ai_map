# CombinationChartCompensateForMissingTimeSeriesValues Property

| CombinationChartCompensateForMissingTimeSeriesValues Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a value indicating whether the visualization should inject empty values for missing time series data.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CombinationChart Class](T_Spotfire_Dxp_Application_Visuals_CombinationChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)