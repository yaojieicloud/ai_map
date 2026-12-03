# DataFunctionCollectionAddNew Method

| DataFunctionCollectionAddNew Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)from a[DataFunctionDefinition](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md).Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)