# DocumentNodeListBaseTInternalInsert Method

| DocumentNodeListBaseTInternalInsert Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Inserts an element into this collection at the specified index.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void InternalInsert( int index, T item )
```

##### Parameters
indexType:SystemInt32The zero-based index at whichitemshould be inserted.itemType:[T](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md)The object to insert. The value can benull.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | indexis less than 0 or it is equal to or greater than[Count](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Count.md). |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNodeListBaseT Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)