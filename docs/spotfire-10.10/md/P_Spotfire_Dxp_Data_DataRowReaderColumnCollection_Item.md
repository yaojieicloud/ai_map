# DataRowReaderColumnCollectionItem Property (Int32)

| DataRowReaderColumnCollectionItem Property (Int32) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the column at the specified index in the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataRowReaderColumn this[ int index ] { get; }
```

##### Parameters
indexType:SystemInt32The index.
##### Return Value
Type:[DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)The column at the index.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if theindexis outside the bounds of this collection. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRowReaderColumnCollection Class](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)