# WaferMapLayerCollectionRemove Method

| WaferMapLayerCollectionRemove Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes the specifiedlayerfrom this collection.Namespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Remove( Layer layer )
```

##### Parameters
layerType:[Spotfire.Dxp.Application.Visuals.LayersLayer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md)The layer to remove.
##### Return Value
Type:Booleantrueif the layer was successfully removed from this collection; otherwisefalse.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown whenlayerisnull. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[WaferMapLayerCollection Class](T_Spotfire_Dxp_Application_Visuals_WaferMap_WaferMapLayerCollection.md)[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)