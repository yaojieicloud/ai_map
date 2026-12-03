# CustomWorkerFactoryTWorker, TModel Class

| CustomWorkerFactoryTWorker, TModel Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for factories that create a[CustomWorkerTModel, TItem](T_Spotfire_Dxp_Application_Extension_CustomWorker_2.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.ThreadingWorkerFactory](T_Spotfire_Dxp_Framework_Threading_WorkerFactory.md)[Spotfire.Dxp.Framework.ThreadingWorkerFactory](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)TWorker,TModelSpotfire.Dxp.Application.ExtensionCustomWorkerFactoryTWorker, TModelNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CustomWorkerFactory<TWorker, TModel> : WorkerFactory<TWorker, TModel> where TWorker : Worker where TModel : DocumentNode
```

##### Type Parameters
TWorkerThe type of the worker.TModelThe type of the worker model.
The CustomWorkerFactoryTWorker, TModel type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomWorkerFactoryTWorker, TModel](M_Spotfire_Dxp_Application_Extension_CustomWorkerFactory_2__ctor.md) | Creates a new instance. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_2_CreateCore.md) | Override this method to create the new Worker.(Inherited from[WorkerFactoryTWorker, TModel](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetCachingBehaviorCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_GetCachingBehaviorCore.md) | Override this method to specify the caching behavior of results of a work item. Default is no caching.(Inherited from[WorkerFactory](T_Spotfire_Dxp_Framework_Threading_WorkerFactory.md).) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetItemKeyCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_2_GetItemKeyCore.md) | Override this method to provide your item key. Must be overridden when a caching behavior is specified. This key normally maps to the properties you have to read from the WorkItem in DoWorkCore(TModel, TItem).(Inherited from[WorkerFactoryTWorker, TModel](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md).) |
|   | [GetModelKeyCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_2_GetModelKeyCore.md) | Override this method to provide your model key. This key normally maps to the properties you have to read from the document node in the worker.(Inherited from[WorkerFactoryTWorker, TModel](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md).) |
|   | [GetThreadingModelCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_GetThreadingModelCore.md) | Specifies the threading model of the Worker. Override this method to specify a threading model. Default is dedicated thread.(Inherited from[WorkerFactory](T_Spotfire_Dxp_Framework_Threading_WorkerFactory.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [GetWorkerModelTriggerCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_2_GetWorkerModelTriggerCore.md) | Override this method to provide a trigger that triggers when the properties that the worker uses changes. The default implementation returns NeverTrigger.(Inherited from[WorkerFactoryTWorker, TModel](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md).) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)