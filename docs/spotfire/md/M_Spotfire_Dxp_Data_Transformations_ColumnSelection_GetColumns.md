# ColumnSelectionGetColumns Method

| ColumnSelectionGetColumns Method | Spotfire 15.1 API Reference |
| --- | --- |
Returns the columns inreadermatching this selection.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColumnSelection Class](T_Spotfire_Dxp_Data_Transformations_ColumnSelection.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)