# DocumentNodeListTInsertRange Method

| DocumentNodeListTInsertRange Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Inserts the elements of the specified collection at the

            specified index in this collection.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNodeListT Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)