# WaferMapLayerCollectionAddDuplicate Method

| WaferMapLayerCollectionAddDuplicate Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md)to the collection that is a duplicate of the specifiedlayer.

            Only layers that are part of this collection can be duplicated.Namespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Layer AddDuplicate( Layer layer )
```

##### Parameters
layerType:[Spotfire.Dxp.Application.Visuals.LayersLayer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md)The layer to duplicate.
##### Return Value
Type:[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md)A new[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md)instance.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown whenlayerisnull. |
| ArgumentException | Thrown when the supplied layer is not in this collection. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[WaferMapLayerCollection Class](T_Spotfire_Dxp_Application_Visuals_WaferMap_WaferMapLayerCollection.md)[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)