# StdfTableReaderTryParseFormatHeader Method

| StdfTableReaderTryParseFormatHeader Method | Spotfire 15.1 API Reference |
| --- | --- |
Given an input stream, this method tries to parse the first line as an STDF file header.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static bool TryParseFormatHeader( TextReader reader )
```

##### Parameters
readerType:System.IOTextReaderThe input provider.
##### Return Value
Type:BooleanTrue if the file starts with an STDF header; otherwise, false.
## Remarks

---
The method throws exception only in case of I/O problems, and never when there are

            format issues. The reason is to avoid inconvenient hangs in debugger sessions, when trap on

            exception is turned on and the application searches for a matching file type.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[StdfTableReader Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)