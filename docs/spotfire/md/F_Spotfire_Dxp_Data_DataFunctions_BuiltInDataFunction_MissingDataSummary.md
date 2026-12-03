# BuiltInDataFunctionMissingDataSummary Field

| BuiltInDataFunctionMissingDataSummary Field | Spotfire 15.1 API Reference |
| --- | --- |
A built-in data function for summary of missing data.Note:Empty string values are not included in

             the count, only empty (null) values. You can use transformations on your data to replace values before running

             this data function.
The function takes the following inputs: data - The data table or columns containing missing values.

Outputs: data_summaryA table summarizing missing data information across the entire input data table.row_summaryA table summarizing missing data information across rows.column_summaryA table summarizing missing data information across columns.
Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static readonly BuiltInDataFunction MissingDataSummary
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