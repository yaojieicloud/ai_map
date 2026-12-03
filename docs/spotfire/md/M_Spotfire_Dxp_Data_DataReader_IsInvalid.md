# DataReaderIsInvalid Method

| DataReaderIsInvalid Method | Spotfire 15.1 API Reference |
| --- | --- |
Return whether value in the specified column is invalid or set to null.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataReader Class](T_Spotfire_Dxp_Data_DataReader.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)