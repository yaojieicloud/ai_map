# DataFunctionCollectionItem Property

| DataFunctionCollectionItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the element at the specified index.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataFunction this[ int index ] { get; }
```

##### Parameters
indexType:SystemInt32The zero-based index of the element to get.
##### Return Value
Type:[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)The element at the specified index.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | index is less than zero or index is equal to or greater than[Count](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection_Count.md). |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)