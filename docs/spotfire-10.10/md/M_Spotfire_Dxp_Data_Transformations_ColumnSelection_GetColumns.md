# ColumnSelectionGetColumns Method

| ColumnSelectionGetColumns Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Returns the columns inreadermatching this selection.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IEnumerable<DataRowReaderColumn> GetColumns( DataRowReader reader )
```

##### Parameters
readerType:[Spotfire.Dxp.DataDataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)The reader to look for columns in.
##### Return Value
Type:IEnumerable[DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)Any columns matching the selection.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColumnSelection Class](T_Spotfire_Dxp_Data_Transformations_ColumnSelection.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)