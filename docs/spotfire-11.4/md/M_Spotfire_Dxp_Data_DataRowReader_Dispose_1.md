# DataRowReaderDispose Method (Boolean)

| DataRowReaderDispose Method (Boolean) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Call when the caller is finished using the data reader.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRowReader Class](T_Spotfire_Dxp_Data_DataRowReader.md)Dispose Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)