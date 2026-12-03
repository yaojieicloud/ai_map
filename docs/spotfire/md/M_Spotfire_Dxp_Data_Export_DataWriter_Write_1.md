# DataWriterWrite Method (Stream, DataRowReader, DataRowReaderColumnCollection)

| DataWriterWrite Method (Stream, DataRowReader, DataRowReaderColumnCollection) | Spotfire 15.1 API Reference |
| --- | --- |
Writes data from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)to the specified stream.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)Write Overload[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)