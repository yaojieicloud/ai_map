# WorkItem Class

| WorkItem Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for work items. Inherit from this class to

            declare custom worker input and result properties.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ThreadingWorkItem[Spotfire.Dxp.Data.VirtualColumnsVirtualValueRequest](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest.md)Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class WorkItem : IDisposable
```

The WorkItem type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [WorkItem](M_Spotfire_Dxp_Framework_Threading_WorkItem__ctor.md) | Creates a new instance. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [HasImmutableResult](P_Spotfire_Dxp_Framework_Threading_WorkItem_HasImmutableResult.md) | Gets a value indicating whether this instance has immutable result. |
|   | [ImmutableResult](P_Spotfire_Dxp_Framework_Threading_WorkItem_ImmutableResult.md) | Gets the immutable result. |
|   | [IsCanceled](P_Spotfire_Dxp_Framework_Threading_WorkItem_IsCanceled.md) | Returns true if the work item has been canceled. |
|   | [IsResultValid](P_Spotfire_Dxp_Framework_Threading_WorkItem_IsResultValid.md) | Returns true if the work item result is valid in the live document. This will be false if the worker model changed after the work item was added to the dispatcher. |
|   | [ModelGeneration](P_Spotfire_Dxp_Framework_Threading_WorkItem_ModelGeneration.md) | Gets the associated worker model generation. This can be used by the worker to cache information based on the worker model state. Should be avoided whenever possible. Caching should instead be handled via the caching behavior, the model key and item key functions of the worker factory. |
|   | [Tag](P_Spotfire_Dxp_Framework_Threading_WorkItem_Tag.md) | Gets or sets a tag object. The tag object can be used to associate information with the work item. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Framework_Threading_WorkItem_Dispose.md) | Frees up resources. |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Framework_Threading_WorkItem_Dispose_1.md) | Override this method to release unmanaged and - optionally - managed resources. |
|   | [Equals](M_Spotfire_Dxp_Framework_Threading_WorkItem_Equals.md) | Determines whether the specified obj is the same instance as the current work item.(OverridesObjectEquals(Object).) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetHashCode](M_Spotfire_Dxp_Framework_Threading_WorkItem_GetHashCode.md) | Serves as a hash function for a particular type.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [PushResultHandlerTItem](M_Spotfire_Dxp_Framework_Threading_WorkItem_PushResultHandler__1.md) | Adds a result handler to the top of the stack of result handlers. The handler must call ReturnItem when it is finished with the work item. |
|   | [ReadModelTModel](M_Spotfire_Dxp_Framework_Threading_WorkItem_ReadModel__1.md) | Allows reading the associated worker model in a thread-safe way. |
|   | [ReturnItem](M_Spotfire_Dxp_Framework_Threading_WorkItem_ReturnItem.md) | Signals that a worker or result handler is finished with the work item. The method then passes the work item to the next handler in the stack. |
|   | [SetImmutableResult](M_Spotfire_Dxp_Framework_Threading_WorkItem_SetImmutableResult.md) | Sets the immutable result. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[Spotfire.Dxp.Framework.ThreadingWorkDispatcherTItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.ThreadingWorker](T_Spotfire_Dxp_Framework_Threading_Worker.md)