# DataRowReaderColumnCollectionItem Property (Int32)

| DataRowReaderColumnCollectionItem Property (Int32) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the column at the specified index in the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRowReaderColumnCollection Class](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)