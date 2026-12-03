# ModLayerCollectionMove Method (ModLayer, Int32)

| ModLayerCollectionMove Method (ModLayer, Int32) | Spotfire 15.1 API Reference |
| --- | --- |
Move the specified layer to indextoIndex.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Move( ModLayer layer, int toIndex )
```

##### Parameters
layerType:[Spotfire.Dxp.Application.ModsModLayer](T_Spotfire_Dxp_Application_Mods_ModLayer.md)A layer in the collection.toIndexType:SystemInt32The destination to move the layer to.
##### Return Value
Type:Booleantrueif the layer could be found in the collection, otherwisefalse.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | IftoIndexis greater than or equal to the size of the collection. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8
## See Also

---

##### Reference
[ModLayerCollection Class](T_Spotfire_Dxp_Application_Mods_ModLayerCollection.md)Move Overload[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)