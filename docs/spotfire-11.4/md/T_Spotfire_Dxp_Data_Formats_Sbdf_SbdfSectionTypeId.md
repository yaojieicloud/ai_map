# SbdfSectionTypeId Enumeration

| SbdfSectionTypeId Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Type identifiers for SBDF sections and subsections.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public enum SbdfSectionTypeId
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Unknown | 0 | An unknown section type. |
|   | FileHeader | 1 | A file header section. |
|   | TableMetadata | 2 | A table metadata section, marking the beginning of a complete table. |
|   | TableSlice | 3 | A table slice section. |
|   | ColumnSlice | 4 | A column slice section. |
|   | TableEnd | 5 | Marks the end of a complete data table. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)