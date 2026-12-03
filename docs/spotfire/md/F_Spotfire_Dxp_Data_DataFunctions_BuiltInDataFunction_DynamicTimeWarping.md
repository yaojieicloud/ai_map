# BuiltInDataFunctionDynamicTimeWarping Field

| BuiltInDataFunctionDynamicTimeWarping Field | Spotfire 15.1 API Reference |
| --- | --- |
A built-in data function for applying dynamic time warping (DTW) on a set of sequences.
The function takes the following inputs: sequence_data - A data table containing numeric data to be used to measure similarities between sequences. For a given sequence, the order of the rows in the data table must correspond to the order of the data points in the sequence. sequence_id - An ID column identifying the sequence that each row in sequence_data belongs to. The column must contain at least two distinct values (one reference value and at least one other value to compare against the reference).reference_id - The ID of the reference sequence to compare all other sequences against. The reference ID must be a value included in sequence_id and is case-sensitive.extrapolation - (Optional) A boolean indicating whether to extrapolate (in addition to interpolating) missing values. Used when there are leading or trailing missing values. If set to False, and leading or trailing missing data are found, the rows will be removed. Default is False.normalization - (Optional) An optional string parameter indicating a method to use for normalization. Default is None. Allowed values (case-insensitive): meanz-scoremin-maxstandard-deviationdetrending - (Optional) A boolean indicating whether detrending (adjusting data to get rid of long-term trends) should be applied. If set to True, linear detrending is applied as a preprocessing step. Default is False.smoothing - (Optional) An integer indicating the size window to use for smoothing. If a valid value is provided, a moving average smoothing is applied as a preprocessing step. Valid values are integers greater than one and less than or equal to the number of rows for the smallest sequence. Default is None.result_type - (Optional) A string indicating the level of detail returned in the results. Default is minimal. Allowed values (case-insensitive): minimaldetailedcomplete

Outputs: warp_distanceA data table containing the warping distance for each feature and comparison sequence pair. This is the only output returned when result_type is minimal.warp_metricsA data table containing the warping distance, path length and additional metrics for each feature and comparison sequence pair. This output is returned when result_type is detailed or complete. warp_pathsA data table containing the dynamic time warping paths. For each comparison sequence and feature, the (Reference, Comparison) pair indicates the mapping of the corresponding sequence to the warped sequence. This output is returned when result_type is detailed or complete.processed_sequence_dataA data table containing the intermediate sequence data after any specified preprocessing was applied to the first input data. This is the actual data that was used as the input to the dynamic time warping calculation. This output is returned when result_type is complete.
Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static readonly BuiltInDataFunction DynamicTimeWarping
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