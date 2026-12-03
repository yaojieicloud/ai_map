# ImageLayerLoad Method (Stream)

| ImageLayerLoad Method (Stream) | Spotfire 15.1 API Reference |
| --- | --- |
Loads the image from the specified stream into this[ImageLayer](T_Spotfire_Dxp_Application_Visuals_Maps_ImageLayer.md)instance.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Load( Stream stream )
```

##### Parameters
streamType:System.IOStreamThe stream to load from.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifstreamisnull. |

## Remarks

---
Supported file formats are: PNG, JPEG, BMP, TIFF and GIF. EMF and WMF files are supported on Windows only.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ImageLayer Class](T_Spotfire_Dxp_Application_Visuals_Maps_ImageLayer.md)Load Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)