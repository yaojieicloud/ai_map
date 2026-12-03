# StdfTableWriter Constructor (Stream, StdfTableMetadata, Encoding, String)

| StdfTableWriter Constructor (Stream, StdfTableMetadata, Encoding, String) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[StdfTableWriter](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter.md)class.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[StdfTableWriter Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter.md)StdfTableWriter Overload[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)