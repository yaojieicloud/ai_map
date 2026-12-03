# DocumentNodeListBaseTInternalMove Method

| DocumentNodeListBaseTInternalMove Method | Spotfire 15.1 API Reference |
| --- | --- |
Moves the item at the specified index to a new location in the collection.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected void InternalMove( int fromIndex, int toIndex )
```

##### Parameters
fromIndexType:SystemInt32The zero-based index specifying the location of the item to be moved.toIndexType:SystemInt32The zero-based index specifying the new location of the item.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | One of the indexes is less than zero or is greater than or equal to the number of items in the collection. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNodeListBaseT Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)