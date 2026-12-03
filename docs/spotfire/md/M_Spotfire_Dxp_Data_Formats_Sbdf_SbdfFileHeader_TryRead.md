# SbdfFileHeaderTryRead Method

| SbdfFileHeaderTryRead Method | Spotfire 15.1 API Reference |
| --- | --- |
Reads and validates a file header in the currentreader.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SbdfFileHeader Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader.md)[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)