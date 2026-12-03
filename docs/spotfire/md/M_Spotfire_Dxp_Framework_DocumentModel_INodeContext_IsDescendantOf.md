# INodeContextIsDescendantOf Method

| INodeContextIsDescendantOf Method | Spotfire 15.1 API Reference |
| --- | --- |
Determines whether this instance is a descendant of the specified node.

            Note: A node is not considered a descendant of itself.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
bool IsDescendantOf( DocumentNode node )
```

##### Parameters
nodeType:[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)The potential ancestor node.
##### Return Value
Type:Booleantrueif this instance is a descendant of the

            specified node; otherwise,false.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[INodeContext Interface](T_Spotfire_Dxp_Framework_DocumentModel_INodeContext.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)