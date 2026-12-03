# DocumentNodeListTItem Property

| DocumentNodeListTItem Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the element at the specified index.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNodeListT Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)