# MapChartLayerCollectionAddNewImageLayer Method (String)

| MapChartLayerCollectionAddNewImageLayer Method (String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new image layer to this collection, using the specified file.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[MapChartLayerCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayerCollection.md)AddNewImageLayer Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)