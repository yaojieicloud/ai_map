# DataFunctionCollectionAddNew Method (String, DataFunctionDefinition)

| DataFunctionCollectionAddNew Method (String, DataFunctionDefinition) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)from a[DataFunctionDefinition](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md).Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataFunction AddNew( string suggestedName, DataFunctionDefinition dataFunctionDefinition )
```

##### Parameters
suggestedNameType:SystemStringThe suggested name of the function.dataFunctionDefinitionType:[Spotfire.Dxp.Data.DataFunctionsDataFunctionDefinition](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md)The function definition.
##### Return Value
Type:[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)The newly added[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thesuggestedNameor thedataFunctionDefinitionis null. |
| ArgumentException | Thrown if the suggested name is the empty string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md)AddNew Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)