# DataFunctionCollectionRemove Method

| DataFunctionCollectionRemove Method | Spotfire 15.1 API Reference |
| --- | --- |
Remove a function.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Remove( DataFunction function )
```

##### Parameters
functionType:[Spotfire.Dxp.Data.DataFunctionsDataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)The function to remove.
##### Return Value
Type:BooleanTrue if the function was part of the collection and could be removed, false otherwise.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thefunctionis null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)