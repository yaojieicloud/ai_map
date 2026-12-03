# UndoableListTAddRange Method

| UndoableListTAddRange Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds the elements of the specified collection to the end of this[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md).Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableListT Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)