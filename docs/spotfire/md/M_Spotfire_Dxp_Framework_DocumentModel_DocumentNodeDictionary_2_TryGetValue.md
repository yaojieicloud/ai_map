# DocumentNodeDictionaryTKey, TValueTryGetValue Method

| DocumentNodeDictionaryTKey, TValueTryGetValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the value associated with the specifiedkey.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetValue( TKey key, out TValue value )
```

##### Parameters
keyType:[TKey](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)The key.valueType:[TValue](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)The value.
##### Return Value
Type:Booleantrueif the value was found;falseotherwise.
##### Implements
IDictionaryTKey, TValueTryGetValue(TKey, TValue)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNodeDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)