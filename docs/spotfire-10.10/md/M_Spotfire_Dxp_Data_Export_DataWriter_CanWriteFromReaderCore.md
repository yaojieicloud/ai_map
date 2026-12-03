# DataWriterCanWriteFromReaderCore Method

| DataWriterCanWriteFromReaderCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a value indicating whether[Write(Stream, DataRowReader, DataRowReaderColumnCollection)](M_Spotfire_Dxp_Data_Export_DataWriter_Write_1.md)method has been overridden.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)