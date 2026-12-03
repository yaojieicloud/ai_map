# ExternalEventManagerAddThreadSafeEventHandler Method

| ExternalEventManagerAddThreadSafeEventHandler Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a thread safe event handler which is called when any of the triggers fire.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void AddThreadSafeEventHandler( DocumentNode node, ExternalEventHandler eventHandler, params Trigger[] triggers )
```

##### Parameters
nodeType:[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)A document node.eventHandlerType:[Spotfire.Dxp.Framework.DocumentModelExternalEventHandler](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventHandler.md)The event handler.triggersType:[Spotfire.Dxp.Framework.DocumentModelTrigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The triggers.
## Remarks

---
The eventHandler will be invoked on the Application thread every time the triggers fire, even if

            runtime properties have not been read on the Application thread.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ExternalEventManager Class](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)