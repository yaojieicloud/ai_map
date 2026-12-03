# DocumentNodeDictionaryTKey, TValueTryGetValue Method

| DocumentNodeDictionaryTKey, TValueTryGetValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the value associated with the specifiedkey.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNodeDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)