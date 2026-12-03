# StdfTableReaderReadLine Method

| StdfTableReaderReadLine Method | Spotfire 15.1 API Reference |
| --- | --- |
Reads the end of line marker on the current row. Must be invoked after ReadValue has been called

            for all the columns on the row, and before the first value on the next row can be read.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[StdfTableReader Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)