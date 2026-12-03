# DataWriterWrite Method (Stream, DataRowReader, DataRowReaderColumnCollection)

| DataWriterWrite Method (Stream, DataRowReader, DataRowReaderColumnCollection) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Writes data from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)to the specified stream.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Write( Stream stream, DataRowReader dataRowReader, DataRowReaderColumnCollection columns )
```

##### Parameters
streamType:System.IOStreamThe opened writable stream.dataRowReaderType:[Spotfire.Dxp.DataDataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)The data row reader.columnsType:[Spotfire.Dxp.DataDataRowReaderColumnCollection](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)The columns in the data row reader that 

            should be exported.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)Write Overload[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)