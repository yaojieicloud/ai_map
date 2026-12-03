# BookmarkComponentFlags Enumeration

| BookmarkComponentFlags Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Specifies the components to use when capturing
            a bookmark.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)