# UndoableDictionaryTKey, TValueTryGetValue Method

| UndoableDictionaryTKey, TValueTryGetValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the value associated with the specified key, returningtrueupon success.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)