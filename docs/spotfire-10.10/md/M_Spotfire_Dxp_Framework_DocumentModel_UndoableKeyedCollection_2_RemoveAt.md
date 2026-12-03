# UndoableKeyedCollectionTKey, TNodeRemoveAt Method

| UndoableKeyedCollectionTKey, TNodeRemoveAt Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes theIListTitem at the specified index.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void RemoveAt( int index )
```

##### Parameters
indexType:SystemInt32The zero-based index of the item to remove.
##### Implements
IListTRemoveAt(Int32)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | indexis not a valid index in theIListT. |
| NotSupportedException | TheIListTis read-only. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)