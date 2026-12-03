# ValueRendererResultSetImage Method

| ValueRendererResultSetImage Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the image.Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SetImage( Image image )
```

##### Parameters
imageType:System.DrawingImageThe image.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if passed argument is not a valid Image. |
| ArgumentNullException | Thrown if passed argument isnull. |
| InvalidOperationException | Thrown if set twice. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ValueRendererResult Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererResult.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)