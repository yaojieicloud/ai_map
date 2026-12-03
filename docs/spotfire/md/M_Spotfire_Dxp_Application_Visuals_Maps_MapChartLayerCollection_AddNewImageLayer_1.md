# MapChartLayerCollectionAddNewImageLayer Method (String)

| MapChartLayerCollectionAddNewImageLayer Method (String) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new image layer to this collection, using the specified file.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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

## Remarks

---
Supported file formats are: PNG, JPEG, BMP, TIFF and GIF. EMF and WMF files are supported on Windows only.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[MapChartLayerCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayerCollection.md)AddNewImageLayer Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)