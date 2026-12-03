# DocumentNodeOnReconfigured Method

| DocumentNodeOnReconfigured Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Allows a node to reconfigure itself to a new part of the surrounding document.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual void OnReconfigured()
```

## Remarks

---
This method is called when this node is attached (added to) to the document when it has been moved.

            This method is not called at undo or redo.
The purpose of the method is to allow a node to reconfigure itself depending on the surrounding document. The node may modify its undoable state. These modifications will (in constrast to OnConfigured) be recorded on the undo stack. The node has an owner and can lookup ancestors and services.

This method is called post-order in a depth-first traversal of the sub tree that is being re-attached. The children of the node have already been reconfigured when this method is called but this method has not yet been called on the owner of the node.

Make sure to call base.OnReconfigured() at the start of the overriding method.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)