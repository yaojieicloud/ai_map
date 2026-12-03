# UndoableListTItem Property

| UndoableListTItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets theTat the specified index.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public T this[ int index ] { get; set; }
```

##### Parameters
indexType:SystemInt32The zero-based index of the element to get or set.
##### Return Value
Type:[T](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)The element at the specified index.
##### Implements
IListTItemInt32
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | indexis not a valid index in theIListT. |
| NotSupportedException | The property is set and theIListTis read-only. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableListT Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)