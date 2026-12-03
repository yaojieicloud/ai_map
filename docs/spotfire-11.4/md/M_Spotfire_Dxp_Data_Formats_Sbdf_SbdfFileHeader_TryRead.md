# SbdfFileHeaderTryRead Method

| SbdfFileHeaderTryRead Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Reads and validates a file header in the currentreader.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static bool TryRead( BinaryReader reader, out SbdfFileHeader fileHeader )
```

##### Parameters
readerType:System.IOBinaryReaderThe binary reader.fileHeaderType:[Spotfire.Dxp.Data.Formats.SbdfSbdfFileHeader](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader.md)The resulting file header, ornullif no valid file header could be read.
##### Return Value
Type:BooleanA value indicating whether a valid file header was read.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SbdfFileHeader Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader.md)[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)