# DocumentNodeDuplicateSubtreeT Method

| DocumentNodeDuplicateSubtreeT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Returns a copy of the sub tree spanned from this node that 

            has the same outwards non-owning references. The returned copy will 

            be in state New and is intended to be attached to the document 

            immediately.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)