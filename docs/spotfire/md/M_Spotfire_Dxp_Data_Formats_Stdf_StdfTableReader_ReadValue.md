# StdfTableReaderReadValue Method

| StdfTableReaderReadValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Reads and parses the next value from the input.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Object ReadValue()
```

##### Return Value
Type:ObjectAn object representing the next value on the current row.

            A null value is returned to mark the end of the input.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| FormatException | if the input could not be parsed, or if the input ends in the middle of a row. |
| InvalidOperationException | if all the columns on the current row has been read. |
| ObjectDisposedException | if the reader has been closed. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[StdfTableReader Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)