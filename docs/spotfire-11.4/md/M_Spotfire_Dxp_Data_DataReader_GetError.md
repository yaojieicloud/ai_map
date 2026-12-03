# DataReaderGetError Method

| DataReaderGetError Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the error string of an invalid value in the specified column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public virtual string GetError( int columnIndex )
```

##### Parameters
columnIndexType:SystemInt32Index of the column.
##### Return Value
Type:StringThe error string of an invalid value in the specified column.nullif no error string defined.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataReader Class](T_Spotfire_Dxp_Data_DataReader.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)