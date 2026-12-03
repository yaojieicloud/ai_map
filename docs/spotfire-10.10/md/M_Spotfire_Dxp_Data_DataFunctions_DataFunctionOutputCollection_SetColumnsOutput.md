# DataFunctionOutputCollectionSetColumnsOutput Method (OutputParameter, ColumnsOutputBuilder)

| DataFunctionOutputCollectionSetColumnsOutput Method (OutputParameter, ColumnsOutputBuilder) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the output to add columns to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)SetColumnsOutput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)