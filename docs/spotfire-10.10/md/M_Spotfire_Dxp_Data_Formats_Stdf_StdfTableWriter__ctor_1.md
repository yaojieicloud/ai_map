# StdfTableWriter Constructor (Stream, StdfTableMetadata, Encoding, String)

| StdfTableWriter Constructor (Stream, StdfTableMetadata, Encoding, String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[StdfTableWriter](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter.md)class.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public StdfTableWriter( Stream outputStream, StdfTableMetadata metadata, Encoding encoding, string formatVersion )
```

##### Parameters
outputStreamType:System.IOStreamThe output stream. The StdfTableWriter will close the stream

            when it is disposed.metadataType:[Spotfire.Dxp.Data.Formats.StdfStdfTableMetadata](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableMetadata.md)The table metadata, which must include metadata for all columns.encodingType:System.TextEncodingThe character encoding, which must be UTF8 with or without a byte order mark.formatVersionType:SystemStringThe STDF version to be used, either "1.0" or "2.0".
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[StdfTableWriter Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter.md)StdfTableWriter Overload[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)