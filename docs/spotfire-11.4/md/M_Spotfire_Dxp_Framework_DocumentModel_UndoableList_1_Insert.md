# UndoableListTInsert Method

| UndoableListTInsert Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Inserts an item to theIListTat the specified index.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Insert( int index, T item )
```

##### Parameters
indexType:SystemInt32The zero-based index at which item should be inserted.itemType:[T](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)The object to insert into theIListT.
##### Implements
IListTInsert(Int32, T)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | indexis not a valid index in theIListT. |
| NotSupportedException | TheIListTis read-only. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableListT Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)