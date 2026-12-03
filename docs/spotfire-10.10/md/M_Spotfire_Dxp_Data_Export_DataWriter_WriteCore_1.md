# DataWriterWriteCore Method (Stream, DataTable, IEnumerableInt32, IEnumerableString)

| DataWriterWriteCore Method (Stream, DataTable, IEnumerableInt32, IEnumerableString) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Writes data from a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)to the specified stream.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected abstract void WriteCore( Stream stream, DataTable dataTable, IEnumerable<int> rowIndexes, IEnumerable<string> columnNames )
```

##### Parameters
streamType:System.IOStreamdataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)rowIndexesType:System.Collections.GenericIEnumerableInt32columnNamesType:System.Collections.GenericIEnumerableString
## Remarks

---
This method is called by the Write method.

            Override this method to implement aDataWriter.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)WriteCore Overload[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)