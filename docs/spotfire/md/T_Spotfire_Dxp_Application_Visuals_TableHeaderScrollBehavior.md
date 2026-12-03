# TableHeaderScrollBehavior Enumeration

| TableHeaderScrollBehavior Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Represents table header behavior when scrolling.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)