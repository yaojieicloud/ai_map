# DataWriterWrite Method (Stream, DataTable, IEnumerableInt32, IEnumerableString)

| DataWriterWrite Method (Stream, DataTable, IEnumerableInt32, IEnumerableString) | Spotfire 15.1 API Reference |
| --- | --- |
Writes data from a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)to the specified stream.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Write( Stream stream, DataTable dataTable, IEnumerable<int> rowIndexes, IEnumerable<string> columnNames )
```

##### Parameters
streamType:System.IOStreamThe opened writable stream.dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table.rowIndexesType:System.Collections.GenericIEnumerableInt32The ordered row indexes that should be used to export the data.columnNamesType:System.Collections.GenericIEnumerableStringThe column names in the table that should be exported.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)Write Overload[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)