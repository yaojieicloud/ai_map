# ExternalEventManagerAddThreadSafeEventHandler Method

| ExternalEventManagerAddThreadSafeEventHandler Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a thread safe event handler which is called when any of the triggers fire.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ExternalEventManager Class](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)