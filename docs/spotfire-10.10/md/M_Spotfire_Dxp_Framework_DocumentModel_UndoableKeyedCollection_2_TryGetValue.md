# UndoableKeyedCollectionTKey, TNodeTryGetValue Method

| UndoableKeyedCollectionTKey, TNodeTryGetValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the element associated with the specified key, returningtrueupon success.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)