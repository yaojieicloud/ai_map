# DataRowReaderGetColumnsCore Method

| DataRowReaderGetColumnsCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The implementor should provide a list of[DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)s that it

            returns.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected abstract IEnumerable<DataRowReaderColumn> GetColumnsCore()
```

##### Return Value
Type:IEnumerable[DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)
## Remarks

---
This method is only called once.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRowReader Class](T_Spotfire_Dxp_Data_DataRowReader.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)