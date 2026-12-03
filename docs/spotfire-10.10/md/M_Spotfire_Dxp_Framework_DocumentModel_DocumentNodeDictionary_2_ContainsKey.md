# DocumentNodeDictionaryTKey, TValueContainsKey Method

| DocumentNodeDictionaryTKey, TValueContainsKey Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Determines whether theIDictionaryTKey, TValuecontains an element with the specified key.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNodeDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)