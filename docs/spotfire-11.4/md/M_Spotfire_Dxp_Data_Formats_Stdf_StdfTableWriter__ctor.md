# StdfTableWriter Constructor (Stream, StdfTableMetadata)

| StdfTableWriter Constructor (Stream, StdfTableMetadata) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[StdfTableWriter](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter.md)class.Namespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public StdfTableWriter( Stream outputStream, StdfTableMetadata metadata )
```

##### Parameters
outputStreamType:System.IOStreamThe output stream. The StdfTableWriter will close the stream

            when it is disposed. By default, an UTF8 encoding with a BOM will be used.metadataType:[Spotfire.Dxp.Data.Formats.StdfStdfTableMetadata](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableMetadata.md)The table metadata, which must include metadata for all columns.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StdfTableWriter Class](T_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter.md)StdfTableWriter Overload[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)