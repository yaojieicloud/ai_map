# DataReaderIsInvalid Method

| DataReaderIsInvalid Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Return whether value in the specified column is invalid or set to null.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract bool IsInvalid( int columnIndex )
```

##### Parameters
columnIndexType:SystemInt32Index of the column.
##### Return Value
Type:Booleantrueif the value in the specified column is invalid or set to null; otherwise,false.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataReader Class](T_Spotfire_Dxp_Data_DataReader.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)