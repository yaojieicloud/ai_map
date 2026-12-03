# DataRowReaderColumnGetFormattedCursor Method (IDataFormatter)

| DataRowReaderColumnGetFormattedCursor Method (IDataFormatter) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Get a formatted cursor for retrieving the formatted values from

            this column with a specified formatter. The cursor will contain the

            formatted value in the current row after[MoveNext](M_Spotfire_Dxp_Data_DataRowReader_MoveNext.md)has been called.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRowReaderColumn Class](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)GetFormattedCursor Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)