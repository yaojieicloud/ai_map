# SbdfSectionTypeId Enumeration

| SbdfSectionTypeId Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Type identifiers for SBDF sections and subsections.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)