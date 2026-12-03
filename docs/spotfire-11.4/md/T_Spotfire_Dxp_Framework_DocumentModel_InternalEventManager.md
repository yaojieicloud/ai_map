# InternalEventManager Class

| InternalEventManager Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
A manager for internal event handlers.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.DocumentModelInternalEventManagerNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public sealed class InternalEventManager
```

The InternalEventManager type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddEventHandler(InternalEventHandler, Trigger)](M_Spotfire_Dxp_Framework_DocumentModel_InternalEventManager_AddEventHandler_1.md) | Adds an event handler which is called when any of the specified triggers fire. |
|   | [AddEventHandler(InternalEventExecutionMode, InternalEventHandler, Trigger)](M_Spotfire_Dxp_Framework_DocumentModel_InternalEventManager_AddEventHandler.md) | Adds an event handler which is called when any of the specified triggers fire. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Internal events may only be listened to by document nodes. Instances ofInternalEventManagercannot be created through the API.

            Classes deriving from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)shall override[DeclareInternalEventHandlers(InternalEventManager)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeclareInternalEventHandlers.md)in order to

            listen to internal events.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)