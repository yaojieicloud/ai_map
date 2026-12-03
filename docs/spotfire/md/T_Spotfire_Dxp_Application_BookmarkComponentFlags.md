# BookmarkComponentFlags Enumeration

| BookmarkComponentFlags Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Specifies the components to use when capturing
            a bookmark.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[FlagsAttribute] [PersistenceVersionAttribute(8, 0)] public enum BookmarkComponentFlags
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | None | 0 | Indicates that no components are captured. |
|   | ActivePage | 1 | The active page is captured. |
|   | ActiveVisual | 2 | The active visualization is captured. |
|   | FilterSettings | 4 | The filter settings are captured. |
|   | MarkedRecords | 8 | The marked rows are captured. |
|   | FilterOrganization | 16 | The filter organization is captured. |
|   | Properties | 32 | The document, data and column properties are captured. |
|   | PageConfiguration | 64 | The configuration of the page, including layout and configuration of visuals, is captured. |
|   | All | 127 | All available components are captured. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)