# DataTableGetRows Method (IEnumerableInt32, DataValueCursor)

| DataTableGetRows Method (IEnumerableInt32, DataValueCursor) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Enumerates a subset of the rows for the columns specified by the given
```csharp
valueCursors
```
s.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IEnumerable<DataRow> GetRows( IEnumerable<int> rowIndexes, params DataValueCursor[] valueCursors )
```

##### Parameters
rowIndexesType:System.Collections.GenericIEnumerableInt32The row indexes to enumerate.valueCursorsType:[Spotfire.Dxp.DataDataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)Specifies what columns to include in the enumeration and are used to

            access the individual data values for each row.
##### Return Value
Type:IEnumerable[DataRow](T_Spotfire_Dxp_Data_DataRow.md)An enumeration of the rows in the subset.
## Examples

---

```csharp
DataTable table; DataValueCursor<int> cursor1 = DataValueCursor.Create<int>(table.Columns["Column1"]); DataValueCursor<double> cursor2 = DataValueCursor.CreateNumeric(table.Columns["Column2"]); DataValueCursor<string> cursor3 = DataValueCursor.CreateFormatted(table.Columns["Column3"]); DataSelection selection; foreach (DataRow row in table.GetRows(selection, cursor1, cursor2, cursor3)) { int rowIndex = row.Index; int value1 = cursor1.CurrentValue; double value2 = cursor2.CurrentValue; string value3 = cursor3.CurrentValue; DoSomething(rowIndex, value1, value2, value3); }
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)GetRows Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)