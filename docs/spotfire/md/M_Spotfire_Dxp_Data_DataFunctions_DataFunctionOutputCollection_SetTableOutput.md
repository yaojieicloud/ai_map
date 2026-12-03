# DataFunctionOutputCollectionSetTableOutput Method (OutputParameter, TableOutputBuilder)

| DataFunctionOutputCollectionSetTableOutput Method (OutputParameter, TableOutputBuilder) | Spotfire 15.1 API Reference |
| --- | --- |
Sets the output to create a new[DataTable](T_Spotfire_Dxp_Data_DataTable.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetTableOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)