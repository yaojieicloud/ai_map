# UndoableKeyedCollectionTKey, TNodeRemove Method (TKey)

| UndoableKeyedCollectionTKey, TNodeRemove Method (TKey) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the element with the specified key, returningtrueif this instance contained 

            an element with the specified key prior to the removal.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Remove( TKey key )
```

##### Parameters
keyType:[TKey](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)The key of the element to remove.
##### Return Value
Type:Booleantrueif this instance contained an element that has just been removed; otherwisefalse.

            If this instance did not contain an element with the specified key,false is returned.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)Remove Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)