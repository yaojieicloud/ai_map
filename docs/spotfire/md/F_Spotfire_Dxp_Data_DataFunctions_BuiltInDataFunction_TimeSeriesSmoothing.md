# BuiltInDataFunctionTimeSeriesSmoothing Field

| BuiltInDataFunctionTimeSeriesSmoothing Field | Spotfire 15.1 API Reference |
| --- | --- |
A built-in data function for smoothing time series data.
The function takes the following inputs: measurement_col - The measurement column for which to calculate the smoothing. Any numerical data type can be used. smoother - (Optional) The smoothing method to apply. Can be either Supersmoother (default), LOESS, or Exponential. The input is case insensitive. Supersmoother Friedman's supersmoother is an extension of the LOESS method, designed to produce a smooth curve that captures both the underlying trend and the fluctuations in the data.LOESS Locally Estimated Scatterplot Smoothing (LOESS) is often used when the time series has non-linear patterns or is sensitive to outliers. It can capture these patterns and reduce the impact of outliers on the smoothed line. Exponential Simple exponential smoothing is used for smoothing time series data without a clear trend or seasonality, particularly for data with much noise or random fluctuations.smoothing_level - (Optional) The smoothing level for the selected smoothing method. The smoothing level has different meanings for the various methods. Supersmoother The alpha value. It must be a real value between 0 and 1. A value of 0 corresponds to no smoothing and a value of 1 corresponds to the maximum smoothing. If nothing is specified, the alpha is determined automatically. LOESS The span value. Either the proportion of data points to use for each local fit (a real number between 0-1), or the explicit number of data points to use (an integer larger than 1). Default is 0.25. Exponential The smoothing level. A high value gives more weight to the most recent observation and produces a smoother curve. A low value gives less weight to the most recent observation and produces a curve with more fluctuations. The value should be a real number between 0 and 1. Default is 0.25.index_col - (Optional) An index column for the input data, for use with the Supersmoother or LOESS smoothing methods. Supports date/time and numeric data types. The index must be unique. If no column is selected, an evenly spaced integer index is created. Not applicable for Exponential.

Outputs:
Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static readonly BuiltInDataFunction TimeSeriesSmoothing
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