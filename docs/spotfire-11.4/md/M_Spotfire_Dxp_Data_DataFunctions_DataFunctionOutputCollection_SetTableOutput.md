# DataFunctionOutputCollectionSetTableOutput Method (OutputParameter, TableOutputBuilder)

| DataFunctionOutputCollectionSetTableOutput Method (OutputParameter, TableOutputBuilder) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the output to create a new[DataTable](T_Spotfire_Dxp_Data_DataTable.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public TableOutput SetTableOutput( OutputParameter outputParameter, TableOutputBuilder newTableOutputBuilder )
```

##### Parameters
outputParameterType:[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)The output parameter.newTableOutputBuilderType:[Spotfire.Dxp.Data.DataFunctionsTableOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_TableOutputBuilder.md)The builder that will produce the appropriate configuration.
##### Return Value
Type:[TableOutput](T_Spotfire_Dxp_Data_DataFunctions_TableOutput.md)The newly created[TableOutput](T_Spotfire_Dxp_Data_DataFunctions_TableOutput.md).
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
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetTableOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)