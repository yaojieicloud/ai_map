# UndoableKeyedCollectionTKey, TNodeInsertRange Method

| UndoableKeyedCollectionTKey, TNodeInsertRange Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Inserts the elements of the specifiedcollectionat

            the specifiedindex.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)