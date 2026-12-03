# DataTableGetRows Method (IEnumerableInt32, DataValueCursor)

| DataTableGetRows Method (IEnumerableInt32, DataValueCursor) | Spotfire 15.1 API Reference |
| --- | --- |
Enumerates a subset of the rows for the columns specified by the given
```csharp
valueCursors
```
s.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)GetRows Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)