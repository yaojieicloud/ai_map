# DocumentNodeDictionaryTKey, TValueRemove Method (KeyValuePairTKey, TValue)

| DocumentNodeDictionaryTKey, TValueRemove Method (KeyValuePairTKey, TValue) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the first occurrence of a specific object from theICollectionT.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool Remove( KeyValuePair<TKey, TValue> item )
```

##### Parameters
itemType:System.Collections.GenericKeyValuePair[TKey](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md),[TValue](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)The object to remove from theICollectionT.
##### Return Value
Type:Booleantrue if item was successfully removed from theICollectionT; otherwise, false. This method also returns false if item is not found in the originalICollectionT.
##### Implements
ICollectionTRemove(T)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotSupportedException | TheICollectionTis read-only. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNodeDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)Remove Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)