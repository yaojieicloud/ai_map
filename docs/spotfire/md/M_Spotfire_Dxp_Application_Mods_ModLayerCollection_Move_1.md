# ModLayerCollectionMove Method (Int32, Int32)

| ModLayerCollectionMove Method (Int32, Int32) | Spotfire 15.1 API Reference |
| --- | --- |
Move the layer from indexfromIndexto indextoIndex.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Move( int fromIndex, int toIndex )
```

##### Parameters
fromIndexType:SystemInt32The index of the layer to move.toIndexType:SystemInt32The destination to move the layer to.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | One of the indexes is less than zero or is greater than or equal to the number of items in the collection. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8
## See Also

---

##### Reference
[ModLayerCollection Class](T_Spotfire_Dxp_Application_Mods_ModLayerCollection.md)Move Overload[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)