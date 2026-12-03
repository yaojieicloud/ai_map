# RenderHint Enumeration

| RenderHint Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
RenderHint indicating what the 
            result will be used for.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public enum RenderHint
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Display | 0 | Render for more permanent display. For example, when finished zooming or animating. |
|   | TransientDisplay | 1 | Render an intermediate state. For example, while zooming or animating. This is always eventually followed by another call with theDisplayhint set. |
|   | Export | 2 | Render for high quality export. |
|   | Print | 3 | Render to printer. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)