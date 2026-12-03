# UndoableListTInsertRange Method

| UndoableListTInsertRange Method | Spotfire 15.1 API Reference |
| --- | --- |
Inserts the elements of the specified collection at the 

            specifiedindexin this[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md).Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void InsertRange( int index, IEnumerable<T> collection )
```

##### Parameters
indexType:SystemInt32The position in the list where the collection

            should be inserted.collectionType:System.Collections.GenericIEnumerable[T](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)The collection whose elements should be inserted into the[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md). The collection itself cannot be null, 

            but it can contain elements that are null, if type T is a reference type.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableListT Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)