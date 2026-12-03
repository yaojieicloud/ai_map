# UndoableDictionaryTKey, TValueTryGetValue Method

| UndoableDictionaryTKey, TValueTryGetValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the value associated with the specified key, returningtrueupon success.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetValue( TKey key, out TValue value )
```

##### Parameters
keyType:[TKey](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)The key of the value to get.valueType:[TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)When this method returns, contains the value associated with 

            the specified key, if the key is found; otherwise, the default value for the type 

            of the value parameter. This parameter is can be passed uninitialized.
##### Return Value
Type:Booleantrueif this instance contains an element with the specified key; otherwise,false.
##### Implements
IDictionaryTKey, TValueTryGetValue(TKey, TValue)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)