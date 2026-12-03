# WorkerFactoryTWorker, TModel Class

| WorkerFactoryTWorker, TModel Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Template base class for all factory classes that createWorkerinstances.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.ThreadingWorkerFactory](T_Spotfire_Dxp_Framework_Threading_WorkerFactory.md)Spotfire.Dxp.Framework.ThreadingWorkerFactoryTWorker, TModel[Spotfire.Dxp.Application.ExtensionCustomWorkerFactoryTWorker, TModel](T_Spotfire_Dxp_Application_Extension_CustomWorkerFactory_2.md)Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class WorkerFactory<TWorker, TModel> : WorkerFactory where TWorker : Worker where TModel : DocumentNode
```

##### Type Parameters
TWorkerThe type of the worker.TModelThe type of the worker model.
The WorkerFactoryTWorker, TModel type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_2_CreateCore.md) | Override this method to create the new Worker. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetCachingBehaviorCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_GetCachingBehaviorCore.md) | Override this method to specify the caching behavior of results of a work item. Default is no caching.(Inherited from[WorkerFactory](T_Spotfire_Dxp_Framework_Threading_WorkerFactory.md).) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetItemKeyCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_2_GetItemKeyCore.md) | Override this method to provide your item key. Must be overridden when a caching behavior is specified. This key normally maps to the properties you have to read from the WorkItem in DoWorkCore(TModel, TItem). |
|   | [GetModelKeyCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_2_GetModelKeyCore.md) | Override this method to provide your model key. This key normally maps to the properties you have to read from the document node in the worker. |
|   | [GetThreadingModelCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_GetThreadingModelCore.md) | Specifies the threading model of the Worker. Override this method to specify a threading model. Default is dedicated thread.(Inherited from[WorkerFactory](T_Spotfire_Dxp_Framework_Threading_WorkerFactory.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [GetWorkerModelTriggerCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_2_GetWorkerModelTriggerCore.md) | Override this method to provide a trigger that triggers when the properties that the worker uses changes. The default implementation returns NeverTrigger. |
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
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[Spotfire.Dxp.Framework.ThreadingWorker](T_Spotfire_Dxp_Framework_Threading_Worker.md)