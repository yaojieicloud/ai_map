# CustomVisualViewAddEventHandler Method

| CustomVisualViewAddEventHandler Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds an event handler which is called when any of the triggers fire.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomVisualView Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)