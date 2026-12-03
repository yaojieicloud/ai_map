# CombinationChartCompensateForMissingTimeSeriesValues Property

| CombinationChartCompensateForMissingTimeSeriesValues Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a value indicating whether the visualization should inject empty values for missing time series data.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CombinationChart Class](T_Spotfire_Dxp_Application_Visuals_CombinationChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)