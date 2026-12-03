# CustomWorkerTModel, TItem Class

| CustomWorkerTModel, TItem Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for custom workers.

            To create a custom worker, inherit from this class and implement eitherDoWorkCoreorDoBatchWorkCore
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.ThreadingWorker](T_Spotfire_Dxp_Framework_Threading_Worker.md)[Spotfire.Dxp.Framework.ThreadingWorker](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)TModel,TItemSpotfire.Dxp.Application.ExtensionCustomWorkerTModel, TItemNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class CustomWorker<TModel, TItem> : Worker<TModel, TItem> where TModel : DocumentNode where TItem : WorkItem
```

##### Type Parameters
TModelWorkerModel type.TItemWorkItem type.
The CustomWorkerTModel, TItem type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomWorkerTModel, TItem](M_Spotfire_Dxp_Application_Extension_CustomWorker_2__ctor.md) | Creates a new instance. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [MaxBatchSize](P_Spotfire_Dxp_Framework_Threading_Worker_MaxBatchSize.md) | Gets or sets the maximum batch size. The default value is 1.(Inherited from[Worker](T_Spotfire_Dxp_Framework_Threading_Worker.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Cancel](M_Spotfire_Dxp_Framework_Threading_Worker_2_Cancel.md) | Cancel the work item.(Inherited from[WorkerTModel, TItem](T_Spotfire_Dxp_Framework_Threading_Worker_2.md).) |
|   | [CreateBatchPredicateCore](M_Spotfire_Dxp_Framework_Threading_Worker_2_CreateBatchPredicateCore.md) | Override to customize how work items are selected for batch work. The default implementation returns null, which selects all work items.(Inherited from[WorkerTModel, TItem](T_Spotfire_Dxp_Framework_Threading_Worker_2.md).) |
|   | [Dispose](M_Spotfire_Dxp_Framework_Threading_Worker_Dispose.md) | Override this method to clean up resources.(Inherited from[Worker](T_Spotfire_Dxp_Framework_Threading_Worker.md).) |
|   | [DoBatchWorkCore](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoBatchWorkCore.md) | Override this method to handle a batch of work items at a time. You must call ReturnItem for each work item in the batch. The default implementation calls DoWorkCore(TModel, TItem) followed by ReturnItem for each work item.(Inherited from[WorkerTModel, TItem](T_Spotfire_Dxp_Framework_Threading_Worker_2.md).) |
|   | [DoWorkCore](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoWorkCore.md) | Override this method to handle a single work item at a time. This method is called by DoBatchWorkCore. The default implementation does nothing.(Inherited from[WorkerTModel, TItem](T_Spotfire_Dxp_Framework_Threading_Worker_2.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetServiceTService](M_Spotfire_Dxp_Framework_Threading_Worker_2_GetService__1.md) | Gets the service of the given type. This method provides access to services on the analysis application level and upwards.(Inherited from[WorkerTModel, TItem](T_Spotfire_Dxp_Framework_Threading_Worker_2.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[WorkerTModel, TItemDoWorkCore(TModel, TItem)](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoWorkCore.md)[WorkerTModel, TItemDoBatchWorkCore(IListTItem)](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoBatchWorkCore.md)