# InternalEventManager Class

| InternalEventManager Class | Spotfire 15.1 API Reference |
| --- | --- |
A manager for internal event handlers.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.DocumentModelInternalEventManagerNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)