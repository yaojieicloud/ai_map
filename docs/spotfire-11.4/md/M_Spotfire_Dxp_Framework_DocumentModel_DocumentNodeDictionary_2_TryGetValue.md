# DocumentNodeDictionaryTKey, TValueTryGetValue Method

| DocumentNodeDictionaryTKey, TValueTryGetValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the value associated with the specifiedkey.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNodeDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)