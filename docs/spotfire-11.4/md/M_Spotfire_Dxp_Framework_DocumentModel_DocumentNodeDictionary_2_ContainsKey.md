# DocumentNodeDictionaryTKey, TValueContainsKey Method

| DocumentNodeDictionaryTKey, TValueContainsKey Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Determines whether theIDictionaryTKey, TValuecontains an element with the specified key.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool ContainsKey( TKey key )
```

##### Parameters
keyType:[TKey](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)The key to locate in theIDictionaryTKey, TValue.
##### Return Value
Type:Booleantrue if theIDictionaryTKey, TValuecontains an element with the key; otherwise, false.
##### Implements
IDictionaryTKey, TValueContainsKey(TKey)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | key is null. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNodeDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)