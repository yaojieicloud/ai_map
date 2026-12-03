# ExternalEventManagerAddEventHandler Method

| ExternalEventManagerAddEventHandler Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds an event handler which is called when any of the triggers fire.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void AddEventHandler( ExternalEventHandler eventHandler, params Trigger[] triggers )
```

##### Parameters
eventHandlerType:[Spotfire.Dxp.Framework.DocumentModelExternalEventHandler](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventHandler.md)The event handler.triggersType:[Spotfire.Dxp.Framework.DocumentModelTrigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The triggers.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ExternalEventManager Class](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)