# DataColumnCollectionItem Property (Int32)

| DataColumnCollectionItem Property (Int32) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get a column with a given index.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)