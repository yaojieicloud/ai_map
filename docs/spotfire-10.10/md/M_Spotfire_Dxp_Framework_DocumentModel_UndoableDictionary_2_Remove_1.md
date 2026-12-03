# UndoableDictionaryTKey, TValueRemove Method (TKey)

| UndoableDictionaryTKey, TValueRemove Method (TKey) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the element with the specified key from theIDictionaryTKey, TValue.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[UndoableDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)Remove Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)