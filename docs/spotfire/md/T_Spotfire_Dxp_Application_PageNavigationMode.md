# PageNavigationMode Enumeration

| PageNavigationMode Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Used to specify the current navigation mode.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(43, 0)] public enum PageNavigationMode
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Tabs | 0 | Tabs should be used to navigate between pages. |
|   | Links | 1 | Links should be used to navigate between pages. Links to navigate to the next and previous pages are shown, together with direct navigation links to a few adjacent pages. |
|   | None | 2 | Users should not be able to navigate between pages directly. Navigation links are shown that allows the user to move back and forth in the history of visited pages. |
|   | Off | 3 | The navigation area is off. No navigation links of any kind are shown. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)