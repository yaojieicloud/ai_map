# InternalEventManagerAddEventHandler Method (InternalEventHandler, Trigger)

| InternalEventManagerAddEventHandler Method (InternalEventHandler, Trigger) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds an event handler which is called when any of the specified triggers fire.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void AddEventHandler( InternalEventHandler eventHandler, params Trigger[] triggers )
```

##### Parameters
eventHandlerType:[Spotfire.Dxp.Framework.DocumentModelInternalEventHandler](T_Spotfire_Dxp_Framework_DocumentModel_InternalEventHandler.md)The event handler.triggersType:[Spotfire.Dxp.Framework.DocumentModelTrigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The triggers that specify when the event handler shall be called.
## Remarks

---
This method is the same as calling[AddEventHandler(InternalEventExecutionMode, InternalEventHandler, Trigger)](M_Spotfire_Dxp_Framework_DocumentModel_InternalEventManager_AddEventHandler.md)and passing[ExecuteInCurrentView](T_Spotfire_Dxp_Framework_DocumentModel_InternalEventExecutionMode.md)as the execution mode.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[InternalEventManager Class](T_Spotfire_Dxp_Framework_DocumentModel_InternalEventManager.md)AddEventHandler Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)