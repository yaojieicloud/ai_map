# TextAreaImageResolveCallback Delegate

| TextAreaImageResolveCallback Delegate | Spotfire 15.1 API Reference |
| --- | --- |
Will be called when Rtf to Html conversion needs to

            resolve an image in the content. The image will be provided

            as input to the method and the Uri pointing to the image should be returned.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)