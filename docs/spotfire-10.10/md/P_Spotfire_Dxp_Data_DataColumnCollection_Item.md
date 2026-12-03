# DataColumnCollectionItem Property (Int32)

| DataColumnCollectionItem Property (Int32) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Get a column with a given index.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataColumn this[ int index ] { get; }
```

##### Parameters
indexType:SystemInt32The index of the column to retrieve.
##### Return Value
Type:[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The column at the given index.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the index is out of range. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)