# DataFunctionOutputCollectionSetRowsOutput Method (OutputParameter, DataTable)

| DataFunctionOutputCollectionSetRowsOutput Method (OutputParameter, DataTable) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the output to adding rows for theoutputParameter. Matching will occur automatically.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public RowsOutput SetRowsOutput( OutputParameter outputParameter, DataTable table )
```

##### Parameters
outputParameterType:[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)The output parameter.tableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The table to add rows to.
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetRowsOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)