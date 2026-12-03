# INodeContext Interface

| INodeContext Interface | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
An interface which declares methods for accessing the context of a node.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)