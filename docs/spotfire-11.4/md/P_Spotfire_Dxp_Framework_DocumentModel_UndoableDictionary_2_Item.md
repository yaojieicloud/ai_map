# UndoableDictionaryTKey, TValueItem Property

| UndoableDictionaryTKey, TValueItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets theTValuewith the specified key.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)