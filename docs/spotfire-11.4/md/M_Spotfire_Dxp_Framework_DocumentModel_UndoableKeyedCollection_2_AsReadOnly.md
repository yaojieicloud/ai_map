# UndoableKeyedCollectionTKey, TNodeAsReadOnly Method

| UndoableKeyedCollectionTKey, TNodeAsReadOnly Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Returns a read-onlyIListTcontaining the elements in this collection.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IList<TNode> AsReadOnly()
```

##### Return Value
Type:IList[TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)AnIListTcontaining the elements in this collection.
## Remarks

---
Changed made to this collection are not reflected by the returned list.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)