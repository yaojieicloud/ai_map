# SbdfFileHeader Class

| SbdfFileHeader Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents the file header (which identifies the file type) of an SBDF file.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.Formats.SbdfSbdfSectionHeader](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfSectionHeader.md)Spotfire.Dxp.Data.Formats.SbdfSbdfFileHeaderNamespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class SbdfFileHeader : SbdfSectionHeader
```

The SbdfFileHeader type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [MajorVersion](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader_MajorVersion.md) | Gets the major version of Sbdf used in this file. |
|   | [MinorVersion](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader_MinorVersion.md) | Gets the minor version of Sbdf used in this file. |
|   | [SectionType](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader_SectionType.md) | Gets the type tag used to identify a file header section.(Overrides[SbdfSectionHeaderSectionType](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfSectionHeader_SectionType.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Read](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader_Read.md) | Reads a file header section from an input stream. |
|   | [ReadAfterTypeCheck](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader_ReadAfterTypeCheck.md) | Reads a file header section without the section type from an input stream. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryRead](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader_TryRead.md) | Reads and validates a file header in the current reader. |
|   | [Write](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader_Write.md) | Writes this file header to an output stream. |
|   | [WriteCurrentVersion](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader_WriteCurrentVersion.md) | Writes the current version of the file header to an output stream. |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [CurrentMajorVersion](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader_CurrentMajorVersion.md) | The current major version of SBDF. |
|   | [CurrentMinorVersion](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader_CurrentMinorVersion.md) | The current minor version of SBDF. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)