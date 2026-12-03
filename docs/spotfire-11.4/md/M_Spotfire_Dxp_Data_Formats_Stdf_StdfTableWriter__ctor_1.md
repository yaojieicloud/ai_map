# StdfTableWriter Constructor (Stream, StdfTableMetadata, Encoding, String)

| StdfTableWriter Constructor (Stream, StdfTableMetadata, Encoding, String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[StdfTableWriter](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter.md)class.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfTableWriter Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter.md)StdfTableWriter Overload[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)