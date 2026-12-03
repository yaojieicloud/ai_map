# SbdfSectionHeaderReadSectionHeader Method (BinaryReader, SbdfSectionTypeId)

| SbdfSectionHeaderReadSectionHeader Method (BinaryReader, SbdfSectionTypeId) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Reads a section header of a certain type from an input stream.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static SbdfSectionHeader ReadSectionHeader( BinaryReader reader, SbdfSectionTypeId expectedType )
```

##### Parameters
readerType:System.IOBinaryReaderThe input stream.expectedTypeType:[Spotfire.Dxp.Data.Formats.SbdfSbdfSectionTypeId](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfSectionTypeId.md)The expected section type.
##### Return Value
Type:[SbdfSectionHeader](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfSectionHeader.md)A new section header instance.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SbdfSectionHeader Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfSectionHeader.md)ReadSectionHeader Overload[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)