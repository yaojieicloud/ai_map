# InternalEventManagerAddEventHandler Method (InternalEventHandler, Trigger)

| InternalEventManagerAddEventHandler Method (InternalEventHandler, Trigger) | Spotfire 15.1 API Reference |
| --- | --- |
Adds an event handler which is called when any of the specified triggers fire.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[InternalEventManager Class](T_Spotfire_Dxp_Framework_DocumentModel_InternalEventManager.md)AddEventHandler Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)