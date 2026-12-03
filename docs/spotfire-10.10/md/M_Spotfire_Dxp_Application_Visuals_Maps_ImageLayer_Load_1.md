# ImageLayerLoad Method (String)

| ImageLayerLoad Method (String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Loads the image with the specified file name into this[ImageLayer](T_Spotfire_Dxp_Application_Visuals_Maps_ImageLayer.md)instance.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Load( string fileName )
```

##### Parameters
fileNameType:SystemStringThe name of the file, including full path.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown iffileNameisnull. |
| ArgumentException | Thrown iffileNameis empty. |
| FileNotFoundException | Thrown if the file is not found. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ImageLayer Class](T_Spotfire_Dxp_Application_Visuals_Maps_ImageLayer.md)Load Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)