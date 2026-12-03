# DocumentNodeListTItem Property

| DocumentNodeListTItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the element at the specified index.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public T this[ int index ] { get; set; }
```

##### Parameters
indexType:SystemInt32The zero-based index of the element to get.
##### Return Value
Type:[T](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md)The element at the specified index.
##### Implements
IListTItemInt32
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | index is less than zero or index is equal to or greater than[Count](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Count.md). |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNodeListT Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)