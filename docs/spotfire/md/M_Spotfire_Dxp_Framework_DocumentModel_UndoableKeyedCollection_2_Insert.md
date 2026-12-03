# UndoableKeyedCollectionTKey, TNodeInsert Method

| UndoableKeyedCollectionTKey, TNodeInsert Method | Spotfire 15.1 API Reference |
| --- | --- |
Inserts an item to theIListTat the specified index.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Insert( int index, TNode item )
```

##### Parameters
indexType:SystemInt32The zero-based index at which item should be inserted.itemType:[TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)The object to insert into theIListT.
##### Implements
IListTInsert(Int32, T)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | indexis not a valid index in theIListT. |
| NotSupportedException | TheIListTis read-only. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)