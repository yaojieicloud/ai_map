# DocumentNodeDuplicateSubtreeT Method

| DocumentNodeDuplicateSubtreeT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Returns a copy of the sub tree spanned from this node that 

            has the same outwards non-owning references. The returned copy will 

            be in state New and is intended to be attached to the document 

            immediately.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected T DuplicateSubtree<T>() where T : DocumentNode
```

##### Type Parameters
T
##### Return Value
Type:T
## Remarks

---
If any operations are performed on the document between the 

            construction of the duplicate and its attachement to the document, 

            an inconsistent document may result.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)