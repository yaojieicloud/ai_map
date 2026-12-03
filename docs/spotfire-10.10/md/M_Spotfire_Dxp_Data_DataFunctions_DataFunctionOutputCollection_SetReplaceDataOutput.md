# DataFunctionOutputCollectionSetReplaceDataOutput Method (OutputParameter, ReplaceDataOutputBuilder)

| DataFunctionOutputCollectionSetReplaceDataOutput Method (OutputParameter, ReplaceDataOutputBuilder) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the output to replace data in a new[DataTable](T_Spotfire_Dxp_Data_DataTable.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ReplaceDataOutput SetReplaceDataOutput( OutputParameter outputParameter, ReplaceDataOutputBuilder mappingBuilder )
```

##### Parameters
outputParameterType:[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)The output parameter.mappingBuilderType:[Spotfire.Dxp.Data.DataFunctionsReplaceDataOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_ReplaceDataOutputBuilder.md)The builder that will produce the appropriate configuration.
##### Return Value
Type:[ReplaceDataOutput](T_Spotfire_Dxp_Data_DataFunctions_ReplaceDataOutput.md)The newly created[ReplaceDataOutput](T_Spotfire_Dxp_Data_DataFunctions_ReplaceDataOutput.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if any of the inputs are null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetReplaceDataOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)