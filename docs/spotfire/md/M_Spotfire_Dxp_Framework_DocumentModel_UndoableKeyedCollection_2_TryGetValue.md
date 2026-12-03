# UndoableKeyedCollectionTKey, TNodeTryGetValue Method

| UndoableKeyedCollectionTKey, TNodeTryGetValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the element associated with the specified key, returningtrueupon success.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetValue( TKey key, out TNode value )
```

##### Parameters
keyType:[TKey](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)The key of the element to get.valueType:[TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)When this method returns, contains the element associated with 

            the specified key, if the key is found; otherwise, the default element for the type 

            of the value parameter. This parameter is can be passed uninitialized.
##### Return Value
Type:Booleantrueif this instance contains an element with the specified key; otherwise,false.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)