# DataWriterWrite Method (Stream, DataTable, IEnumerableInt32, IEnumerableString)

| DataWriterWrite Method (Stream, DataTable, IEnumerableInt32, IEnumerableString) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Writes data from a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)to the specified stream.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)Write Overload[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)