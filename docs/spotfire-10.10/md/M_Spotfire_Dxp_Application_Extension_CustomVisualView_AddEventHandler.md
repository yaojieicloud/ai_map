# CustomVisualViewAddEventHandler Method

| CustomVisualViewAddEventHandler Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds an event handler which is called when any of the triggers fire.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected void AddEventHandler( ExternalEventHandler eventHandler, params Trigger[] triggers )
```

##### Parameters
eventHandlerType:[Spotfire.Dxp.Framework.DocumentModelExternalEventHandler](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventHandler.md)The event handler.triggersType:[Spotfire.Dxp.Framework.DocumentModelTrigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The triggers that specify when to call the event handler.
## Remarks

---
The event handler is called on the ApplicationThread but may not modify the document or the associated[CustomVisual](T_Spotfire_Dxp_Application_Extension_CustomVisual.md). It

            shall instead notify the HTML/Javascript part of the UI that it needs to update, which is made with a call to[InvokeClientEventHandler(String, String)](M_Spotfire_Dxp_Application_Extension_CustomVisualView_InvokeClientEventHandler.md).

            Event handlers by themselves are not sufficient to detect all changes to the document when there is a heavy load of modifications and concurrent reads.

            You must also override[OnUpdateRequiredCore](M_Spotfire_Dxp_Application_Extension_CustomVisualView_OnUpdateRequiredCore.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomVisualView Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)