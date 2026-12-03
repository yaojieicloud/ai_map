# CustomNodesAdd Method

| CustomNodesAdd Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds the specified node.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Add( CustomNode node )
```

##### Parameters
nodeType:[Spotfire.Dxp.Application.ExtensionCustomNode](T_Spotfire_Dxp_Application_Extension_CustomNode.md)The node to add.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If the node type is already present in the collection. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomNodes Class](T_Spotfire_Dxp_Application_CustomNodes.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)