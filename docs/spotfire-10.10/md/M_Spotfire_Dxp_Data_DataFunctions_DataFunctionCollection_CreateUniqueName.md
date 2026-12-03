# DataFunctionCollectionCreateUniqueName Method

| DataFunctionCollectionCreateUniqueName Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Create a new unique function name from a suggestion. The

            suggested name is used if possible.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public string CreateUniqueName( string functionName )
```

##### Parameters
functionNameType:SystemStringThe suggested function name.
##### Return Value
Type:StringA function functionName which is unique in the collection.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the suggested name is null or the empty string. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)