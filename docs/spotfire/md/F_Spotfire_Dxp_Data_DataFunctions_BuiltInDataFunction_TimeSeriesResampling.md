# BuiltInDataFunctionTimeSeriesResampling Field

| BuiltInDataFunctionTimeSeriesResampling Field | Spotfire 15.1 API Reference |
| --- | --- |
A built-in data function for resampling time series data.
The function takes the following inputs: ts - A data table or columns where at least one column contains a Time, Date, DateTime, or an index, and each of the other columns contains the values of different variables recorded at the corresponding times. The values can be numeric or non-numeric.index_col - The column containing the timestamps or a numeric index. The index can be a time-related number, for example, elapsed seconds. The index must be unique.rule - (Optional) The resampling frequency. A frequency string, optionally together with a quantifier. Only applicable if the index column is a Date/Time/DateTime column. You must provide either this parameter or a Number of samples. For example, 12hh (12 hours), 3dd (3 days), or wk (one week). Allowed options are (case-insensitive): yy or yearqq or quartermm or monthdd or daywk or weekhh or hourmi or minutess or secondms or millisecondn_samples - (Optional) The number of samples in the resulting data table. Must be an integer between 1 and 500000. You must provide either this parameter or a rule. If this input is provided, rule is ignored. fill_method - (Optional) The method to use to either fill missing values (upsampling) or to aggregate values (downsampling). Default is previous. Allowed options (case-insensitive): nearestlinearpreviousnextmeanmediansum Note that mean, median, and sum are only available for downsampling. Non-numeric columns will use the nearest fill method instead of linear, mean, median, or sum.

Outputs:
Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static readonly BuiltInDataFunction TimeSeriesResampling
```

##### Field Value
Type:[BuiltInDataFunction](T_Spotfire_Dxp_Data_DataFunctions_BuiltInDataFunction.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[BuiltInDataFunction Class](T_Spotfire_Dxp_Data_DataFunctions_BuiltInDataFunction.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)