# INodeContext Interface

| INodeContext Interface | Spotfire 15.1 API Reference |
| --- | --- |
An interface which declares methods for accessing the context of a node.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public interface INodeContext
```

The INodeContext type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [GetAncestorT](M_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetAncestor__1.md) | Returns the closest ancestor node of type T, or null if no such ancestor is found. |
|   | [GetServiceT](M_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetService__1.md) | Gets the service object of the specified type. |
|   | [IsDescendantOf](M_Spotfire_Dxp_Framework_DocumentModel_INodeContext_IsDescendantOf.md) | Determines whether this instance is a descendant of the specified node. Note: A node is not considered a descendant of itself. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)