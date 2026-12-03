# WaferMapLayerCollectionMove Method

| WaferMapLayerCollectionMove Method | Spotfire 15.1 API Reference |
| --- | --- |
Moves the specifiedlayerwithin this collection.Namespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Move( Layer layer, int toIndex )
```

##### Parameters
layerType:[Spotfire.Dxp.Application.Visuals.LayersLayer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md)The layer to move.toIndexType:SystemInt32The index to move the layer to.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown whenlayerisnull. |
| ArgumentException | Thrown whenlayeris not in this collection, ortoIndexis out of bounds |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[WaferMapLayerCollection Class](T_Spotfire_Dxp_Application_Visuals_WaferMap_WaferMapLayerCollection.md)[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)