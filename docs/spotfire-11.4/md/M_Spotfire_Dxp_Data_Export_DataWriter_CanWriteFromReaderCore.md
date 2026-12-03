# DataWriterCanWriteFromReaderCore Method

| DataWriterCanWriteFromReaderCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value indicating whether[Write(Stream, DataRowReader, DataRowReaderColumnCollection)](M_Spotfire_Dxp_Data_Export_DataWriter_Write_1.md)method has been overridden.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual bool CanWriteFromReaderCore()
```

##### Return Value
Type:Boolean
## Remarks

---
Override this method when implementing[Write(Stream, DataRowReader, DataRowReaderColumnCollection)](M_Spotfire_Dxp_Data_Export_DataWriter_Write_1.md)method.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)