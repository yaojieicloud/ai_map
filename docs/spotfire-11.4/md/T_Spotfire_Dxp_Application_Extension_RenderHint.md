# RenderHint Enumeration

| RenderHint Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
RenderHint indicating what the 
            result will be used for.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)