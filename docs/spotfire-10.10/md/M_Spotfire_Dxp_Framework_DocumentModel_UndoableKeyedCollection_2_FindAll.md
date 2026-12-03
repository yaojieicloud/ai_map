# UndoableKeyedCollectionTKey, TNodeFindAll Method

| UndoableKeyedCollectionTKey, TNodeFindAll Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Retrieves the all the elements that match the conditions defined by the specified predicate.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Collection<TNode> FindAll( Predicate<TNode> match )
```

##### Parameters
matchType:SystemPredicate[TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)The Predicate delegate that defines the conditions of the elements to search for.
##### Return Value
Type:Collection[TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)A collection of the matching elements.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)