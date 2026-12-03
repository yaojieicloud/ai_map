# DocumentNodeListTInsertRange Method

| DocumentNodeListTInsertRange Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Inserts the elements of the specified collection at the

            specified index in this collection.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void InsertRange( int index, IEnumerable<T> collection )
```

##### Parameters
indexType:SystemInt32The index where the first element shall be inserted.collectionType:System.Collections.GenericIEnumerable[T](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md)The collection whose elements should 

            be inserted in this collection.

            The collection itself cannot benull, but it can contain elements

            that arenull, if type T is a reference type.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNodeListT Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)