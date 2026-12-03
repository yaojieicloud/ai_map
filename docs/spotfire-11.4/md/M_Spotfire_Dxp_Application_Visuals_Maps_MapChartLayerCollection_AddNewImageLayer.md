# MapChartLayerCollectionAddNewImageLayer Method (Stream)

| MapChartLayerCollectionAddNewImageLayer Method (Stream) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new image layer to this collection, using the specified stream.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public ImageLayer AddNewImageLayer( Stream stream )
```

##### Parameters
streamType:System.IOStreamThe stream to use for creating the image layer.
##### Return Value
Type:[ImageLayer](T_Spotfire_Dxp_Application_Visuals_Maps_ImageLayer.md)The newly created image layer.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifstreamis null. |
| ArgumentException | Thrown if the stream cannot be interpreted as an image. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[MapChartLayerCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayerCollection.md)AddNewImageLayer Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)