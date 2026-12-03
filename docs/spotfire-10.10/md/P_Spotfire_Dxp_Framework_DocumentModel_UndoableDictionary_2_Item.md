# UndoableDictionaryTKey, TValueItem Property

| UndoableDictionaryTKey, TValueItem Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets theTValuewith the specified key.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
| ArgumentNullException | keyis null. |
| KeyNotFoundException | The property is retrieved andkeyis not found. |
| NotSupportedException | The property is set and theIDictionaryTKey, TValueis read-only. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[UndoableDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)