# StdfTableReader Constructor

| StdfTableReader Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[StdfTableReader](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader.md)class.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public StdfTableReader( Stream inputStream )
```

##### Parameters
inputStreamType:System.IOStreamThe input stream. The StdfTableReader takes ownership of the stream and will
            close it when the StdfTableReader is closed or disposed.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | if the input is null or uses an encoding other than UTF8. |
| FormatException | if the input does not begin with an STDF header. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[StdfTableReader Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)