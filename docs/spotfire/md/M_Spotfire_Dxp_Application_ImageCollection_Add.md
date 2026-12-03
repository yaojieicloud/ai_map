# ImageCollectionAdd Method (String, Image, ImageFormat)

| ImageCollectionAdd Method (String, Image, ImageFormat) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Adds an image to the text area. It can be referenced from the HTML content using the key used as filename.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux. Please use Add instead.")] public void Add( string key, Image image, ImageFormat imageFormat )
```

##### Parameters
keyType:SystemStringThe key of the image.imageType:System.DrawingImageThe image to add.imageFormatType:System.Drawing.ImagingImageFormatThe format of the image.
## Version Information

---

##### 
Supported in: 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5
## See Also

---

##### Reference
[ImageCollection Class](T_Spotfire_Dxp_Application_ImageCollection.md)Add Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)