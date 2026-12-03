# ExternalEventManager Class

| ExternalEventManager Class | Spotfire 15.1 API Reference |
| --- | --- |
A manager for external event handlers.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.DocumentModelExternalEventManagerNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class ExternalEventManager : IComponent, IDisposable
```

The ExternalEventManager type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ExternalEventManager](M_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager__ctor.md) | Initializes a new instance of the ExternalEventManager class. |
|   | [ExternalEventManager(IContainer)](M_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager__ctor_1.md) | Initializes a new instance of the ExternalEventManager class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddEventHandler](M_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager_AddEventHandler.md) | Adds an event handler which is called when any of the triggers fire. |
|   | [AddThreadSafeEventHandler](M_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager_AddThreadSafeEventHandler.md) | Adds a thread safe event handler which is called when any of the triggers fire. |
|   | [Dispose](M_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager_Dispose.md) | Performs application-defined tasks associated with freeing, releasing, or resetting unmanaged resources. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Events

---

|   | Name | Description |
| --- | --- | --- |
|   | [Disposed](E_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager_Disposed.md) | Implements IComponent. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IComponentSite](P_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager_System_ComponentModel_IComponent_Site.md) | Implements IComponent. |
Top
## Remarks

---
Create an instance of this class to listen to external events from the document. 

            Dispose the instance when external events from the document are no longer of interest.
When one or more of the document nodes that are listened to with an ExternalEventManager are removed from the document, the ExternalEventManager instance must be disposed. This is required by the document model framework in order to avoid memory leaks.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)