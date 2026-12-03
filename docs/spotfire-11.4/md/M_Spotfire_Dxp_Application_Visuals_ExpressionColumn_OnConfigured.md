# ExpressionColumnOnConfigured Method

| ExpressionColumnOnConfigured Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Allows a node to configure itself to the surrounding document.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected override void OnConfigured()
```

## Remarks

---
This method is called when this node is attached (added to) to the document for the first time.

            This method is not called at undo or redo.
The purpose of the method is to allow a node to configure itself depending on the surrounding document. It may especially configure itself with respect to the DataManager. The node may modify its undoable state. These modifications will not be recorded on the undo stack. The node has an owner and can lookup ancestors and services.

This method is called post-order in a depth-first traversal of the sub tree that is being attached. The children of the node have already been configured when this method is called but this method has not been called on the owner of the node.

Make sure to call base.OnConfigured() at the start of the overriding method.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ExpressionColumn Class](T_Spotfire_Dxp_Application_Visuals_ExpressionColumn.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)