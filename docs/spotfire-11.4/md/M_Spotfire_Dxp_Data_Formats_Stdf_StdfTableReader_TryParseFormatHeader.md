# StdfTableReaderTryParseFormatHeader Method

| StdfTableReaderTryParseFormatHeader Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Given an input stream, this method tries to parse the first line as an STDF file header.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfTableReader Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader.md)[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)