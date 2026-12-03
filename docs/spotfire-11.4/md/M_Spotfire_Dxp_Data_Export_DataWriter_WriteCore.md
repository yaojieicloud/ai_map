# DataWriterWriteCore Method (Stream, DataRowReader, DataRowReaderColumnCollection)

| DataWriterWriteCore Method (Stream, DataRowReader, DataRowReaderColumnCollection) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Writes data from[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)to the specified stream.

            Note that the CanWriteFromReader method must be overridden as well to 

            indicate for API users if the DataWriter has implemented this method.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)WriteCore Overload[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)