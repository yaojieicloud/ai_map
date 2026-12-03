# SbdfSectionTypeId Enumeration

| SbdfSectionTypeId Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Type identifiers for SBDF sections and subsections.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)