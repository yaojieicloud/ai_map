# ImageCollectionTryGetImage Method

| ImageCollectionTryGetImage Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the image with the specified key.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetImage( string key, out Image image )
```

##### Parameters
keyType:SystemStringThe key of the image to get.imageType:System.DrawingImageThe image, if not found null.
##### Return Value
Type:BooleanTrueif the image could be found; otherwiseFalse.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ImageCollection Class](T_Spotfire_Dxp_Application_ImageCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)