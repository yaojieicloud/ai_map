# UndoableKeyedCollectionTKey, TNodeInsertRange Method

| UndoableKeyedCollectionTKey, TNodeInsertRange Method | Spotfire 15.1 API Reference |
| --- | --- |
Inserts the elements of the specifiedcollectionat

            the specifiedindex.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void InsertRange( int index, IEnumerable<TNode> collection )
```

##### Parameters
indexType:SystemInt32The position in the where the elements in the collection

            should be inserted.collectionType:System.Collections.GenericIEnumerable[TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)The collection whose elements should be inserted.

            The collection itself cannot be null or contain any elements that are null.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)