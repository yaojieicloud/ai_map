# StdfTableReaderReadLine Method

| StdfTableReaderReadLine Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Reads the end of line marker on the current row. Must be invoked after ReadValue has been called

            for all the columns on the row, and before the first value on the next row can be read.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfTableReader Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)