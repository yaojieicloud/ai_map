# DataRowCursor Constructor

| DataRowCursor Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Create a new data row cursor given a number of value cursors

            and an enumerator indexes.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRowCursor Class](T_Spotfire_Dxp_Data_DataRowCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)