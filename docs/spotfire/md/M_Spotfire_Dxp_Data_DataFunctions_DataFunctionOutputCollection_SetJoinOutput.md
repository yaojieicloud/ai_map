# DataFunctionOutputCollectionSetJoinOutput Method (OutputParameter, JoinOutputBuilder)

| DataFunctionOutputCollectionSetJoinOutput Method (OutputParameter, JoinOutputBuilder) | Spotfire 15.1 API Reference |
| --- | --- |
Sets the output to join columns to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public JoinOutput SetJoinOutput( OutputParameter outputParameter, JoinOutputBuilder joinColumnsOutputBuilder )
```

##### Parameters
outputParameterType:[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)The output parameter.joinColumnsOutputBuilderType:[Spotfire.Dxp.Data.DataFunctionsJoinOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_JoinOutputBuilder.md)The builder that contains the settings for the operation.
##### Return Value
Type:[JoinOutput](T_Spotfire_Dxp_Data_DataFunctions_JoinOutput.md)The newly created[JoinOutput](T_Spotfire_Dxp_Data_DataFunctions_JoinOutput.md).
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
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetJoinOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)