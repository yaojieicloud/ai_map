# INodeContextGetAncestorT Method

| INodeContextGetAncestorT Method | Spotfire 15.1 API Reference |
| --- | --- |
Returns the closest ancestor node of typeT, 

            ornullif no such ancestor is found.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
T GetAncestor<T>() where T : DocumentNode
```

##### Type Parameters
TThe type of the node.
##### Return Value
Type:TThe closest ancestor node.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[INodeContext Interface](T_Spotfire_Dxp_Framework_DocumentModel_INodeContext.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)