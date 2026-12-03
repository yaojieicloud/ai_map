# ImageCollectionTryGetImage Method (String, Image)

| ImageCollectionTryGetImage Method (String, Image) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Tries to get the image with the specified key.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux. Please use TryGetImage instead.")] public bool TryGetImage( string key, out Image image )
```

##### Parameters
keyType:SystemStringThe key of the image to get.imageType:System.DrawingImageThe image, if not found null.
##### Return Value
Type:BooleanTrueif the image could be found; otherwiseFalse.
## Version Information

---

##### 
Supported in: 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5
## See Also

---

##### Reference
[ImageCollection Class](T_Spotfire_Dxp_Application_ImageCollection.md)TryGetImage Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)