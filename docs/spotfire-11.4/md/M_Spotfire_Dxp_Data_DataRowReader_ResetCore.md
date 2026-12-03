# DataRowReaderResetCore Method

| DataRowReaderResetCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The implementor should implement this method to reset the

            enumerator. If this method is called then the[MoveNextCore](M_Spotfire_Dxp_Data_DataRowReader_MoveNextCore.md)method should return the first row again when called the next time.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected abstract void ResetCore()
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRowReader Class](T_Spotfire_Dxp_Data_DataRowReader.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)