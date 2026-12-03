# TextAreaImageResolveCallback Delegate

| TextAreaImageResolveCallback Delegate | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Will be called when Rtf to Html conversion needs to

            resolve an image in the content. The image will be provided

            as input to the method and the Uri pointing to the image should be returned.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)