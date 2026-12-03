# DataRowReaderColumnGetFormattedCursor Method (IDataFormatter)

| DataRowReaderColumnGetFormattedCursor Method (IDataFormatter) | Spotfire 15.1 API Reference |
| --- | --- |
Get a formatted cursor for retrieving the formatted values from

            this column with a specified formatter. The cursor will contain the

            formatted value in the current row after[MoveNext](M_Spotfire_Dxp_Data_DataRowReader_MoveNext.md)has been called.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataValueCursor<string> GetFormattedCursor( IDataFormatter formatter )
```

##### Parameters
formatterType:[Spotfire.Dxp.Data.FormattersIDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)The formatter that should be used to format the

            values.
##### Return Value
Type:[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor_1.md)StringA cursor which can be used to retrieve the formatted values for

            the current row.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if theformatteris null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRowReaderColumn Class](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)GetFormattedCursor Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)