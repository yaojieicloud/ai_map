# WorkDispatcherTItem Class

| WorkDispatcherTItem Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Allows work items to be queued and sent to a worker for processing.

            A work dispatcher is created by the work manager service.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.ThreadingWorkDispatcher](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md)Spotfire.Dxp.Framework.ThreadingWorkDispatcherTItemNamespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class WorkDispatcher<TItem> : WorkDispatcher where TItem : WorkItem
```

##### Type Parameters
TItemWorkItem type.
The WorkDispatcherTItem type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoCancel](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_AutoCancel.md) | Gets or sets a value indicating whether worker model changes should automatically cancel added work items. The default value is true.(Inherited from[WorkDispatcher](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md).) |
|   | [AutoDisposeItems](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_AutoDisposeItems.md) | Gets or sets a value indicating whether work items should be automatically disposed. The default value is true. Manipulating this flag should be avoided whenever possible. Instead use work item handlers to make sure that work items are not disposed too early.(Inherited from[WorkDispatcher](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md).) |
|   | [IsDisposed](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_IsDisposed.md) | Gets a value indicating whether this instance has been disposed.(Inherited from[WorkDispatcher](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md).) |
|   | [MaxQueueSize](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_MaxQueueSize.md) | Gets or sets the maximum allowed number of items waiting to be dispatched. Before new items are added, items at the back of the queue will be canceled to make room.(Inherited from[WorkDispatcher](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddFirst](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1_AddFirst.md) | Adds the item to the front of the queue. |
|   | [AddLast](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1_AddLast.md) | Adds the item to the back of the queue. |
|   | [AddWorkerModelChangedHandler](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1_AddWorkerModelChangedHandler.md) | Adds a handler for the worker model changed event. If AutoCancel is true, all currently dispatched work items are canceled before this event is raised. The callee would typically invalidate any stored work results, and dispatch new work items when needed. The event can be raised on any thread. |
|   | [Cancel(IEnumerableTItem)](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1_Cancel.md) | Cancel the specified work items. |
|   | [Cancel(TItem)](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1_Cancel_1.md) | Cancel the work item. |
|   | [CancelAll](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_CancelAll.md) | Cancel all work items.(Inherited from[WorkDispatcher](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md).) |
|   | [Dispose](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_Dispose.md) | Cancels all work items and frees up resources.(Inherited from[WorkDispatcher](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [ExecuteSynchronously](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1_ExecuteSynchronously.md) | Executes the item synchronously. This method is suitable when forced to execute items one by one and access the result synchronously. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetItems](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1_GetItems.md) | Gets the work items that are currently waiting to be dispatched. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [RemoveWorkerModelChangedHandler](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1_RemoveWorkerModelChangedHandler.md) | Removes a handler for the worker model changed event. |
|   | [SetItems](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1_SetItems.md) | Sets the items to be dispatched. The first item will be dispatched first. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WaitAll](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1_WaitAll.md) | Waits until all items have been processed. |
Top
## Remarks

---
Before adding items, the[MaxQueueSize](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_MaxQueueSize.md)must be set to an appropriate value.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[Spotfire.Dxp.Framework.ThreadingWorkManager](T_Spotfire_Dxp_Framework_Threading_WorkManager.md)[Spotfire.Dxp.Framework.ThreadingWorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.ThreadingWorker](T_Spotfire_Dxp_Framework_Threading_Worker.md)