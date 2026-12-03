# CustomNodesRemove Method

| CustomNodesRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the specified node.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Remove( CustomNode node )
```

##### Parameters
nodeType:[Spotfire.Dxp.Application.ExtensionCustomNode](T_Spotfire_Dxp_Application_Extension_CustomNode.md)The node to remove.
##### Return Value
Type:Booleantrueif node was successfully removed; otherwise,false. 

            This method also returnsfalseif node is not found.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomNodes Class](T_Spotfire_Dxp_Application_CustomNodes.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)