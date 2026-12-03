# INodeContextGetAncestorT Method

| INodeContextGetAncestorT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Returns the closest ancestor node of typeT, 

            ornullif no such ancestor is found.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[INodeContext Interface](T_Spotfire_Dxp_Framework_DocumentModel_INodeContext.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)