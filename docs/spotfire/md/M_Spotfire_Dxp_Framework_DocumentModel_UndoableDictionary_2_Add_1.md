# UndoableDictionaryTKey, TValueAdd Method (TKey, TValue)

| UndoableDictionaryTKey, TValueAdd Method (TKey, TValue) | Spotfire 15.1 API Reference |
| --- | --- |
Adds an element with the provided key and value to theIDictionaryTKey, TValue.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Add( TKey key, TValue value )
```

##### Parameters
keyType:[TKey](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)The object to use as the key of the element to add.valueType:[TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)The object to use as the value of the element to add.
##### Implements
IDictionaryTKey, TValueAdd(TKey, TValue)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | keyis. |
| ArgumentException | An element with the same key already exists in theIDictionaryTKey, TValue. |
| NotSupportedException | TheIDictionaryTKey, TValueis read-only. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)Add Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)