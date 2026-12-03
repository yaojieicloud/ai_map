# DataFunctionCollectionAddNew Method (String, BuiltInDataFunction)

| DataFunctionCollectionAddNew Method (String, BuiltInDataFunction) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)from a[BuiltInDataFunction](T_Spotfire_Dxp_Data_DataFunctions_BuiltInDataFunction.md).Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataFunction AddNew( string suggestedName, BuiltInDataFunction builtInDataFunction )
```

##### Parameters
suggestedNameType:SystemStringThe suggested name.builtInDataFunctionType:[Spotfire.Dxp.Data.DataFunctionsBuiltInDataFunction](T_Spotfire_Dxp_Data_DataFunctions_BuiltInDataFunction.md)The built-in data function.
##### Return Value
Type:[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)The newly added[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thesuggestedNameis null. |
| ArgumentException | Thrown if thesuggestedName> is the empty string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[DataFunctionCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md)AddNew Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)