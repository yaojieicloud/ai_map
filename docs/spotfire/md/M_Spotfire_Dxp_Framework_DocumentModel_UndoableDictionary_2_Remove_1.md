# UndoableDictionaryTKey, TValueRemove Method (TKey)

| UndoableDictionaryTKey, TValueRemove Method (TKey) | Spotfire 15.1 API Reference |
| --- | --- |
Removes the element with the specified key from theIDictionaryTKey, TValue.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
| ArgumentNullException | keyis. |
| NotSupportedException | TheIDictionaryTKey, TValueis read-only. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)Remove Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)