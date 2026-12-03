# InternalEventManagerAddEventHandler Method (InternalEventExecutionMode, InternalEventHandler, Trigger)

| InternalEventManagerAddEventHandler Method (InternalEventExecutionMode, InternalEventHandler, Trigger) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds an event handler which is called when any of the specified triggers fire.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void AddEventHandler( InternalEventExecutionMode executionMode, InternalEventHandler eventHandler, params Trigger[] triggers )
```

##### Parameters
executionModeType:[Spotfire.Dxp.Framework.DocumentModelInternalEventExecutionMode](T_Spotfire_Dxp_Framework_DocumentModel_InternalEventExecutionMode.md)The execution mode, which controls how the event handler is executed for different views of the document.eventHandlerType:[Spotfire.Dxp.Framework.DocumentModelInternalEventHandler](T_Spotfire_Dxp_Framework_DocumentModel_InternalEventHandler.md)The event handler.triggersType:[Spotfire.Dxp.Framework.DocumentModelTrigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The triggers that specify when the event handler shall be called.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[InternalEventManager Class](T_Spotfire_Dxp_Framework_DocumentModel_InternalEventManager.md)AddEventHandler Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)