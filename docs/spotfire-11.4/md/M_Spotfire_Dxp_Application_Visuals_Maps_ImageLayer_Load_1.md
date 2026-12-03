# ImageLayerLoad Method (String)

| ImageLayerLoad Method (String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Loads the image with the specified file name into this[ImageLayer](T_Spotfire_Dxp_Application_Visuals_Maps_ImageLayer.md)instance.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ImageLayer Class](T_Spotfire_Dxp_Application_Visuals_Maps_ImageLayer.md)Load Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)