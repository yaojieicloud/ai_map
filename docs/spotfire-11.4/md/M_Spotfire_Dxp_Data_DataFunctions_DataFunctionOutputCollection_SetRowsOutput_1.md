# DataFunctionOutputCollectionSetRowsOutput Method (OutputParameter, DataTable)

| DataFunctionOutputCollectionSetRowsOutput Method (OutputParameter, DataTable) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the output to adding rows for theoutputParameter. Matching will occur automatically.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetRowsOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)