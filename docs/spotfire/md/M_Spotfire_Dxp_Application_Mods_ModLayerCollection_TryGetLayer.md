# ModLayerCollectionTryGetLayer Method

| ModLayerCollectionTryGetLayer Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the layer with the specified id.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetLayer( Guid id, out ModLayer layer )
```

##### Parameters
idType:SystemGuidThe id of the layer.layerType:[Spotfire.Dxp.Application.ModsModLayer](T_Spotfire_Dxp_Application_Mods_ModLayer.md)The layer if it could be found, otherwisenull.
##### Return Value
Type:Booleantrueif a layer with the specified id could be found, otherwisefalse.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8
## See Also

---

##### Reference
[ModLayerCollection Class](T_Spotfire_Dxp_Application_Mods_ModLayerCollection.md)[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)