# DocumentNodeDictionaryTKey, TValueRemove Method (KeyValuePairTKey, TValue)

| DocumentNodeDictionaryTKey, TValueRemove Method (KeyValuePairTKey, TValue) | Spotfire 15.1 API Reference |
| --- | --- |
Removes the first occurrence of a specific object from theICollectionT.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNodeDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)Remove Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)