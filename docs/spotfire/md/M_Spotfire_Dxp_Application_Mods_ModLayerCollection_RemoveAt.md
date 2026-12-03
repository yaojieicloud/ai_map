# ModLayerCollectionRemoveAt Method

| ModLayerCollectionRemoveAt Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes the layer at the specified index.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void RemoveAt( int index )
```

##### Parameters
indexType:SystemInt32The zero-based index of the item to remove.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Ifindexis negative, or larger than or equal to the number of items in the collection. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8
## See Also

---

##### Reference
[ModLayerCollection Class](T_Spotfire_Dxp_Application_Mods_ModLayerCollection.md)[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)