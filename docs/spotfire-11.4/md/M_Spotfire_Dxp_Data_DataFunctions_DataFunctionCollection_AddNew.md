# DataFunctionCollectionAddNew Method

| DataFunctionCollectionAddNew Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)from a[DataFunctionDefinition](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md).Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)