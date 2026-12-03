# MapChartLayerCollectionAddNewImageLayer Method (String)

| MapChartLayerCollectionAddNewImageLayer Method (String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new image layer to this collection, using the specified file.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ImageLayer AddNewImageLayer( string fileName )
```

##### Parameters
fileNameType:SystemStringThe name of the file, including full path.
##### Return Value
Type:[ImageLayer](T_Spotfire_Dxp_Application_Visuals_Maps_ImageLayer.md)The newly created image layer.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown iffileNameisnull. |
| ArgumentException | Thrown iffileNameis empty. |
| ArgumentException | Thrown if the file cannot be interpreted as an image. |
| FileNotFoundException | Thrown if the file is not found. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[MapChartLayerCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayerCollection.md)AddNewImageLayer Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)