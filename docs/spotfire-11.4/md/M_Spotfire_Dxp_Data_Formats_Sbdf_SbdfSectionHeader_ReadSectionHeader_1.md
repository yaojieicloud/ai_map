# SbdfSectionHeaderReadSectionHeader Method (BinaryReader, SbdfSectionTypeId)

| SbdfSectionHeaderReadSectionHeader Method (BinaryReader, SbdfSectionTypeId) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Reads a section header of a certain type from an input stream.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SbdfSectionHeader Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfSectionHeader.md)ReadSectionHeader Overload[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)