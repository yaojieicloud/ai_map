# DataTableGetDistinctRows Method

| DataTableGetDistinctRows Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the distinct rows for the specified cursors. Note that this method is not supported for external data tables.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IEnumerable<DataRow> GetDistinctRows( IndexSet rowIndexes, params DataValueCursor[] valueCursors )
```

##### Parameters
rowIndexesType:[Spotfire.Dxp.DataIndexSet](T_Spotfire_Dxp_Data_IndexSet.md)The row indexes to enumerate. May be null for all rows.valueCursorsType:[Spotfire.Dxp.DataDataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)Specifies which columns to include in the enumeration. These are used to

            access the individual data values for each row. You need to specify at least one value cursor.
##### Return Value
Type:IEnumerable[DataRow](T_Spotfire_Dxp_Data_DataRow.md)An enumerator of the distinct rows in the subset. The order of the returned rows is not specified.
## Remarks

---
Note that the Index property on the DataRow will not return any valid values for this method.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)