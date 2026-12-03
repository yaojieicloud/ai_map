# DataFunctionCollectionCreateUniqueName Method

| DataFunctionCollectionCreateUniqueName Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Create a new unique function name from a suggestion. The

            suggested name is used if possible.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)