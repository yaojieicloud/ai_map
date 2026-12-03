# ValueRendererResultSetImageData Method

| ValueRendererResultSetImageData Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the image for this result given a stream of image data.Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void SetImageData( Stream imageData )
```

##### Parameters
imageDataType:System.IOStreamThe image data in a format supported by Spotfire, such as PNG or JPG.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown ifimageDatais in an unsupported format or damaged. |
| ArgumentNullException | Thrown ifimageDataisnull. |
| InvalidOperationException | Thrown if set twice. |

## Remarks

---
Supported file formats are: PNG, JPEG, BMP, TIFF and GIF. EMF and WMF files are supported on Windows only.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5
## See Also

---

##### Reference
[ValueRendererResult Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererResult.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)