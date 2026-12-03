# SbdfSectionHeaderReadSectionHeader Method (BinaryReader, SbdfSectionTypeId)

| SbdfSectionHeaderReadSectionHeader Method (BinaryReader, SbdfSectionTypeId) | Spotfire 15.1 API Reference |
| --- | --- |
Reads a section header of a certain type from an input stream.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SbdfSectionHeader Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfSectionHeader.md)ReadSectionHeader Overload[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)