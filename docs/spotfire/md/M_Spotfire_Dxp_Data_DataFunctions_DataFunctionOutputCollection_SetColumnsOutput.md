# DataFunctionOutputCollectionSetColumnsOutput Method (OutputParameter, ColumnsOutputBuilder)

| DataFunctionOutputCollectionSetColumnsOutput Method (OutputParameter, ColumnsOutputBuilder) | Spotfire 15.1 API Reference |
| --- | --- |
Sets the output to add columns to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ColumnsOutput SetColumnsOutput( OutputParameter outputParameter, ColumnsOutputBuilder addColumnsOutputBuilder )
```

##### Parameters
outputParameterType:[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)The output parameter.addColumnsOutputBuilderType:[Spotfire.Dxp.Data.DataFunctionsColumnsOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_ColumnsOutputBuilder.md)The builder that will produce the appropriate configuration.
##### Return Value
Type:[ColumnsOutput](T_Spotfire_Dxp_Data_DataFunctions_ColumnsOutput.md)The newly created[ColumnsOutput](T_Spotfire_Dxp_Data_DataFunctions_ColumnsOutput.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if any of the inputs are null. |

## Remarks

---
This does not perform a join, instead it assumes the output has a suitable row count for being

            added to the table.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetColumnsOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)