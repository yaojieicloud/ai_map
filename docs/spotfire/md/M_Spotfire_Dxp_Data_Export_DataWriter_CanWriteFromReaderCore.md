# DataWriterCanWriteFromReaderCore Method

| DataWriterCanWriteFromReaderCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a value indicating whether[Write(Stream, DataRowReader, DataRowReaderColumnCollection)](M_Spotfire_Dxp_Data_Export_DataWriter_Write_1.md)method has been overridden.Namespace:[Spotfire.Dxp.Data.Export](N_Spotfire_Dxp_Data_Export.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataWriter Class](T_Spotfire_Dxp_Data_Export_DataWriter.md)[Spotfire.Dxp.Data.Export Namespace](N_Spotfire_Dxp_Data_Export.md)