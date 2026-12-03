# SbdfSectionHeader Class

| SbdfSectionHeader Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Abstract base class for the SBDF section headers. 

            Also provides some internal static utility methods.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.SbdfSbdfSectionHeader[Spotfire.Dxp.Data.Formats.SbdfSbdfFileHeader](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfFileHeader.md)Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)