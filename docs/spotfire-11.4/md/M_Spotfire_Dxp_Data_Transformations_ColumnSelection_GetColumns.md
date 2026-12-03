# ColumnSelectionGetColumns Method

| ColumnSelectionGetColumns Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Returns the columns inreadermatching this selection.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnSelection Class](T_Spotfire_Dxp_Data_Transformations_ColumnSelection.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)