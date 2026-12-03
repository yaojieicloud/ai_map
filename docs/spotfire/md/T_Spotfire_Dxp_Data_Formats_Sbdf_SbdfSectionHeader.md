# SbdfSectionHeader Class

| SbdfSectionHeader Class | Spotfire 15.1 API Reference |
| --- | --- |
Abstract base class for the SBDF section headers. 

            Also provides some internal static utility methods.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.SbdfSbdfSectionHeader[Spotfire.Dxp.Data.Formats.SbdfSbdfFileHeader](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader.md)Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class SbdfSectionHeader
```

The SbdfSectionHeader type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [SectionType](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfSectionHeader_SectionType.md) | Gets the type tag used to identify a section header. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [ReadSectionHeader(BinaryReader)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfSectionHeader_ReadSectionHeader.md) | Reads a section header from an input stream. The section type is inferred from the type tag. |
|   | [ReadSectionHeader(BinaryReader, SbdfSectionTypeId)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfSectionHeader_ReadSectionHeader_1.md) | Reads a section header of a certain type from an input stream. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WriteSectionHeader](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfSectionHeader_WriteSectionHeader.md) | Writes a section header to an output stream. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)