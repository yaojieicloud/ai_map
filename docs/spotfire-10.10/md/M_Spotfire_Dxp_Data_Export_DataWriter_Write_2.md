# DataWriterWrite Method (Stream, DataTable, IEnumerableInt32, IEnumerableString)

| DataWriterWrite Method (Stream, DataTable, IEnumerableInt32, IEnumerableString) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Writes data from a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)to the specified stream.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)Write Overload[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)