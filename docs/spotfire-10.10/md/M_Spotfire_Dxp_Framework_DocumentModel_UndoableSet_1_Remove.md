# UndoableSetTRemove Method

| UndoableSetTRemove Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the specified item from this set, returningtrueif this set contained the item.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[UndoableSetT Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)