# DataFunctionOutputCollectionSetRowsOutput Method (OutputParameter, RowsOutputBuilder)

| DataFunctionOutputCollectionSetRowsOutput Method (OutputParameter, RowsOutputBuilder) | Spotfire 15.1 API Reference |
| --- | --- |
Sets the output to adding rows for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public RowsOutput SetRowsOutput( OutputParameter outputParameter, RowsOutputBuilder addRowsOutputBuilder )
```

##### Parameters
outputParameterType:[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)The output parameter.addRowsOutputBuilderType:[Spotfire.Dxp.Data.DataFunctionsRowsOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_RowsOutputBuilder.md)The builder that contains the settings used to create the output.
##### Return Value
Type:[RowsOutput](T_Spotfire_Dxp_Data_DataFunctions_RowsOutput.md)The newly created[RowsOutput](T_Spotfire_Dxp_Data_DataFunctions_RowsOutput.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if any of the inputs are null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetRowsOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)