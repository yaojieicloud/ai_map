# DataFunctionOutputCollectionSetTableOutput Method (OutputParameter, String)

| DataFunctionOutputCollectionSetTableOutput Method (OutputParameter, String) | Spotfire 15.1 API Reference |
| --- | --- |
Sets the output to create a new[DataTable](T_Spotfire_Dxp_Data_DataTable.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public TableOutput SetTableOutput( OutputParameter outputParameter, string suggestedName )
```

##### Parameters
outputParameterType:[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)The output parameter.suggestedNameType:SystemStringThe suggested name of the new table. If a table with this already exists another unique name will be used.
##### Return Value
Type:[TableOutput](T_Spotfire_Dxp_Data_DataFunctions_TableOutput.md)The newly created[TableOutput](T_Spotfire_Dxp_Data_DataFunctions_TableOutput.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if any of the inputs are null. |
| ArgumentException | Thrown if the suggested name is the empty string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetTableOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)