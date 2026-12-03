# BookmarkComponentFlags Enumeration

| BookmarkComponentFlags Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Specifies the components to use when capturing
            a bookmark.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)