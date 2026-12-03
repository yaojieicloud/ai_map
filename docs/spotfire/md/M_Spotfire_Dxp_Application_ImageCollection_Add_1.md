# ImageCollectionAdd Method (String, Stream)

| ImageCollectionAdd Method (String, Stream) | Spotfire 15.1 API Reference |
| --- | --- |
Adds an image to the text area. It can be referenced from the HTML content using the key used as filename.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Add( string key, Stream imageData )
```

##### Parameters
keyType:SystemStringThe key of the image.imageDataType:System.IOStreamThe image to add. This should be in a format supported by web browsers, for instance PNG or JPG.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifkeyis null, orimageDatais null. |
| ArgumentException | Ifkeyis an empty string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5
## See Also

---

##### Reference
[ImageCollection Class](T_Spotfire_Dxp_Application_ImageCollection.md)Add Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)