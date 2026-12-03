# SbdfFileHeaderTryRead Method

| SbdfFileHeaderTryRead Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Reads and validates a file header in the currentreader.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SbdfFileHeader Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader.md)[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)