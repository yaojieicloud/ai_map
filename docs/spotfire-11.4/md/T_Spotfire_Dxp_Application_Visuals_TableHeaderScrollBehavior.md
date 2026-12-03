# TableHeaderScrollBehavior Enumeration

| TableHeaderScrollBehavior Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents table header behavior when scrolling.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)