# ValueRendererResultSetImage Method

| ValueRendererResultSetImage Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the image.Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ValueRendererResult Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererResult.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)