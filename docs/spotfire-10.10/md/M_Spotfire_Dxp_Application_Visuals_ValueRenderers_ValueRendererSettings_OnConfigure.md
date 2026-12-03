# ValueRendererSettingsOnConfigure Method

| ValueRendererSettingsOnConfigure Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Allows a node to configure itself to the surrounding document.Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected override void OnConfigure()
```

## Remarks

---
This method is called when this node is attached (added to) to the document for the first time.

            This method is not called at undo or redo.
The purpose of the method is to allow a node to configure itself depending on the surrounding document. It may especially configure itself with respect to the DataManager. The node may modify its undoable state. These modifications will not be recorded on the undo stack. The node has an owner and can lookup ancestors and services.

This method is called pre-order in a depth-first traversal of the sub tree that is being attached. The owner of the node has been configured when this method is called but the children of the node have not been configured yet.

Make sure to call base.OnConfigure() at the start of the overriding method.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ValueRendererSettings Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererSettings.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)