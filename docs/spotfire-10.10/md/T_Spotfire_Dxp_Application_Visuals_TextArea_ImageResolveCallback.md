# TextAreaImageResolveCallback Delegate

| TextAreaImageResolveCallback Delegate | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Will be called when Rtf to Html conversion needs to

            resolve an image in the content. The image will be provided

            as input to the method and the Uri pointing to the image should be returned.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public delegate Uri ImageResolveCallback( Image image )
```

##### Parameters
imageType:System.DrawingImageThe image to resolve Uri for.
##### Return Value
Type:Uri
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)