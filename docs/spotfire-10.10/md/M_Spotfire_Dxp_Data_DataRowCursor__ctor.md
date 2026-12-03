# DataRowCursor Constructor

| DataRowCursor Constructor | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Create a new data row cursor given a number of value cursors

            and an enumerator indexes.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRowCursor Class](T_Spotfire_Dxp_Data_DataRowCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)