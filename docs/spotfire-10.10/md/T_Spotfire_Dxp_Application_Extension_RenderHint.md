# RenderHint Enumeration

| RenderHint Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
RenderHint indicating what the 
            result will be used for.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)