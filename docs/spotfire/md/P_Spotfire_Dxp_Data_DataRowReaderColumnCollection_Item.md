# DataRowReaderColumnCollectionItem Property (Int32)

| DataRowReaderColumnCollectionItem Property (Int32) | Spotfire 15.1 API Reference |
| --- | --- |
Gets the column at the specified index in the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRowReaderColumnCollection Class](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)