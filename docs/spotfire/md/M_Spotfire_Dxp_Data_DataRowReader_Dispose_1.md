# DataRowReaderDispose Method (Boolean)

| DataRowReaderDispose Method (Boolean) | Spotfire 15.1 API Reference |
| --- | --- |
Call when the caller is finished using the data reader.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void Dispose( bool disposing )
```

##### Parameters
disposingType:SystemBooleantrue if called from Dispose(); false if 

            called from finalizer.
## Examples

---
Implementing classes should use the following pattern
```csharp
protected override void Dispose(bool disposing) { if (disposing) { // Release managed resources. } // Release unmanaged resources. // Set large fields to null. // Call Dispose on your base class. base.Dispose(disposing); }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRowReader Class](T_Spotfire_Dxp_Data_DataRowReader.md)Dispose Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)