# UndoableKeyedCollectionTKey, TNodeAsReadOnly Method

| UndoableKeyedCollectionTKey, TNodeAsReadOnly Method | Spotfire 15.1 API Reference |
| --- | --- |
Returns a read-onlyIListTcontaining the elements in this collection.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)