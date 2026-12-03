# DataRowReaderMoveNextCore Method

| DataRowReaderMoveNextCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Advance to the next row.

            The implementor should update all[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)s in the[DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)s

            with values for the next row.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected abstract bool MoveNextCore()
```

##### Return Value
Type:Booleantrueif there are more rows; otherwisefalse.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRowReader Class](T_Spotfire_Dxp_Data_DataRowReader.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)