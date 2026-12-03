# ModLayerCollectionAddLayer Method

| ModLayerCollectionAddLayer Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a layer of the specified typelayerTypeto the visualization.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ModLayer AddLayer( string layerType, string title = null )
```

##### Parameters
layerTypeType:SystemStringThe type of the layer, as defined the mod manifest.title(Optional)Type:SystemStringA title expression for the layer, ornullfor automatic title.
##### Return Value
Type:[ModLayer](T_Spotfire_Dxp_Application_Mods_ModLayer.md)The mod layer.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If no layer with the specified type is defined in the manifest, or if this visualization has no mod defined. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8
## See Also

---

##### Reference
[ModLayerCollection Class](T_Spotfire_Dxp_Application_Mods_ModLayerCollection.md)[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)