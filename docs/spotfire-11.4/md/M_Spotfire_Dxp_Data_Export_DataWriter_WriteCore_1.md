# DataWriterWriteCore Method (Stream, DataTable, IEnumerableInt32, IEnumerableString)

| DataWriterWriteCore Method (Stream, DataTable, IEnumerableInt32, IEnumerableString) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Writes data from a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)to the specified stream.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)WriteCore Overload[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)