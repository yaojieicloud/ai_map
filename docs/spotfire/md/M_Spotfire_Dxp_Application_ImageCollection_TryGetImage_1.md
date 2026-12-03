# ImageCollectionTryGetImage Method (String, Stream)

| ImageCollectionTryGetImage Method (String, Stream) | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the image with the specified key.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetImage( string key, Stream outputStream )
```

##### Parameters
keyType:SystemStringThe key of the image to get.outputStreamType:System.IOStreamThe stream to write image data to.
##### Return Value
Type:BooleanTrueif the image could be found; otherwiseFalse.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifkeyis null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5
## See Also

---

##### Reference
[ImageCollection Class](T_Spotfire_Dxp_Application_ImageCollection.md)TryGetImage Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)