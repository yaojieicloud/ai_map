# DataRowReaderDispose Method (Boolean)

| DataRowReaderDispose Method (Boolean) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Call when the caller is finished using the data reader.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRowReader Class](T_Spotfire_Dxp_Data_DataRowReader.md)Dispose Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)