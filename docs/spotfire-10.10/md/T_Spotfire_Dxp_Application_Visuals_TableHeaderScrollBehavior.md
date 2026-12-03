# TableHeaderScrollBehavior Enumeration

| TableHeaderScrollBehavior Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents table header behavior when scrolling.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(31, 0)] public enum TableHeaderScrollBehavior
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Always | 0 | Always scroll the headers when the table is scrolled. |
|   | Never | 1 | Never scroll the headers. Headers are always frozen. |
|   | Automatic | 2 | Switch automatically between frozen and scrollable headers. When the headers cover almost all of the available table width, the scrolling behaviour changes automatically from frozen to scrollable headers. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)