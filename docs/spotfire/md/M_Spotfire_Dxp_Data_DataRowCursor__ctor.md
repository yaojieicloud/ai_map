# DataRowCursor Constructor

| DataRowCursor Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Create a new data row cursor given a number of value cursors

            and an enumerator indexes.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataRowCursor( IEnumerable<int> rowIndexes, params DataValueCursor[] values )
```

##### Parameters
rowIndexesType:System.Collections.GenericIEnumerableInt32The indexes to enumerate over.valuesType:[Spotfire.Dxp.DataDataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)The value cursors.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRowCursor Class](T_Spotfire_Dxp_Data_DataRowCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)