# UndoableSetTRemove Method

| UndoableSetTRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the specified item from this set, returningtrueif this set contained the item.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Remove( T item )
```

##### Parameters
itemType:[T](T_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1.md)The oitem to remove.
##### Return Value
Type:Booleantrueif the item was removed; otherwise,false.

            This method also returns false if the specified item is not found in this set.
##### Implements
ICollectionTRemove(T)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotSupportedException | TheICollectionTis read-only. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableSetT Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)