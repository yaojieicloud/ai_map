# DataFunctionCollectionRemove Method

| DataFunctionCollectionRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Remove a function.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)