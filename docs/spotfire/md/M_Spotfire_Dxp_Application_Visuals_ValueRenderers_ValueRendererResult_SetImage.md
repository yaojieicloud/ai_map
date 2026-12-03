# ValueRendererResultSetImage Method

| ValueRendererResultSetImage Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Sets the image.Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux. Please use SetImageData instead.")] public void SetImage( Image image )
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
Supported in: 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5
## See Also

---

##### Reference
[ValueRendererResult Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererResult.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)