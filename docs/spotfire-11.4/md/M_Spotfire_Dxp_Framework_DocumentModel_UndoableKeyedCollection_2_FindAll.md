# UndoableKeyedCollectionTKey, TNodeFindAll Method

| UndoableKeyedCollectionTKey, TNodeFindAll Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Retrieves the all the elements that match the conditions defined by the specified predicate.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)