# UndoableDictionaryTKey, TValueRemove Method (TKey)

| UndoableDictionaryTKey, TValueRemove Method (TKey) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the element with the specified key from theIDictionaryTKey, TValue.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Remove( TKey key )
```

##### Parameters
keyType:[TKey](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)The key of the element to remove.
##### Return Value
Type:Booleantrue if the element is successfully removed; otherwise, false.  This method also returns false if key was not found in the originalIDictionaryTKey, TValue.
##### Implements
IDictionaryTKey, TValueRemove(TKey)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | keyis null. |
| NotSupportedException | TheIDictionaryTKey, TValueis read-only. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)Remove Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)