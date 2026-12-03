# DataFunctionOutputCollectionSetJoinOutput Method (OutputParameter, JoinOutputBuilder)

| DataFunctionOutputCollectionSetJoinOutput Method (OutputParameter, JoinOutputBuilder) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the output to join columns to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetJoinOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)