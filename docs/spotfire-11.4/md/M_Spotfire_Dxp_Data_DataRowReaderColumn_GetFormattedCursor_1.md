# DataRowReaderColumnGetFormattedCursor Method (IDataFormatter)

| DataRowReaderColumnGetFormattedCursor Method (IDataFormatter) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get a formatted cursor for retrieving the formatted values from

            this column with a specified formatter. The cursor will contain the

            formatted value in the current row after[MoveNext](M_Spotfire_Dxp_Data_DataRowReader_MoveNext.md)has been called.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRowReaderColumn Class](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)GetFormattedCursor Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)