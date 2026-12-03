# DataFunctionOutputCollectionSetReplaceDataOutput Method (OutputParameter, ReplaceDataOutputBuilder)

| DataFunctionOutputCollectionSetReplaceDataOutput Method (OutputParameter, ReplaceDataOutputBuilder) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the output to replace data in a new[DataTable](T_Spotfire_Dxp_Data_DataTable.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetReplaceDataOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)