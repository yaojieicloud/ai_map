# UndoableDictionaryTKey, TValueAdd Method (TKey, TValue)

| UndoableDictionaryTKey, TValueAdd Method (TKey, TValue) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds an element with the provided key and value to theIDictionaryTKey, TValue.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
| ArgumentNullException | keyis null. |
| ArgumentException | An element with the same key already exists in theIDictionaryTKey, TValue. |
| NotSupportedException | TheIDictionaryTKey, TValueis read-only. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)Add Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)