# UndoableKeyedCollectionTKey, TNodeInsertRange Method

| UndoableKeyedCollectionTKey, TNodeInsertRange Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Inserts the elements of the specifiedcollectionat

            the specifiedindex.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)