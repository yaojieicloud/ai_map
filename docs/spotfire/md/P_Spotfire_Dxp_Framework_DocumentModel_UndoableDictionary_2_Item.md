# UndoableDictionaryTKey, TValueItem Property

| UndoableDictionaryTKey, TValueItem Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets theTValuewith the specified key.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public TValue this[ TKey key ] { get; set; }
```

##### Parameters
keyType:[TKey](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)The key of the element to get or set.
##### Return Value
Type:[TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)The element with the specified key.
##### Implements
IDictionaryTKey, TValueItemTKey
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | keyis. |
| KeyNotFoundException | The property is retrieved andkeyis not found. |
| NotSupportedException | The property is set and theIDictionaryTKey, TValueis read-only. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)