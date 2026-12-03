# ExternalEventManagerAddThreadSafeEventHandler Method

| ExternalEventManagerAddThreadSafeEventHandler Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a thread safe event handler which is called when any of the triggers fire.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ExternalEventManager Class](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)