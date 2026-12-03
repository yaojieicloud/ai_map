# DataWriterWriteCore Method (Stream, DataRowReader, DataRowReaderColumnCollection)

| DataWriterWriteCore Method (Stream, DataRowReader, DataRowReaderColumnCollection) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Writes data from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)to the specified stream.

            Note that the CanWriteFromReader method must be overridden as well to 

            indicate for API users if the DataWriter has implemented this method.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual void WriteCore( Stream stream, DataRowReader dataRowReader, DataRowReaderColumnCollection columns )
```

##### Parameters
streamType:System.IOStreamdataRowReaderType:[Spotfire.Dxp.DataDataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)columnsType:[Spotfire.Dxp.DataDataRowReaderColumnCollection](T_Spotfire_Dxp_Data_DataRowReaderColumnCollection.md)
## Remarks

---
This method is called by the[Write(Stream, DataRowReader, DataRowReaderColumnCollection)](M_Spotfire_Dxp_Data_Export_DataWriter_Write_1.md)method.

            Override this method to implement aDataWriter.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)WriteCore Overload[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)