# UndoableListTAddRange Method

| UndoableListTAddRange Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds the elements of the specified collection to the end of this[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md).Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void AddRange( IEnumerable<T> collection )
```

##### Parameters
collectionType:System.Collections.GenericIEnumerable[T](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)The collection whose elements should be added to the end of the[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md). The collection itself cannot be null, 

            but it can contain elements that are null, if type T is a reference type.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[UndoableListT Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)