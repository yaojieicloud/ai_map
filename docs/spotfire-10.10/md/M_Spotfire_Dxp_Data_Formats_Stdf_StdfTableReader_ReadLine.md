# StdfTableReaderReadLine Method

| StdfTableReaderReadLine Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Reads the end of line marker on the current row. Must be invoked after ReadValue has been called

            for all the columns on the row, and before the first value on the next row can be read.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void ReadLine()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| FormatException | if not at the end of a line. |
| ObjectDisposedException | if the reader has been closed. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[StdfTableReader Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)