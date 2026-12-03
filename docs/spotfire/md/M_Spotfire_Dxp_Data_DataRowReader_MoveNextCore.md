# DataRowReaderMoveNextCore Method

| DataRowReaderMoveNextCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Advance to the next row.

            The implementor should update all[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)s in the[DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)s

            with values for the next row.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRowReader Class](T_Spotfire_Dxp_Data_DataRowReader.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)