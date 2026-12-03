# WorkerFactory Class

| WorkerFactory Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for all factory classes that createWorkerinstances.

            To create a custom worker factory, inherit fromCustomWorkerFactory.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ThreadingWorkerFactory[Spotfire.Dxp.Framework.ThreadingWorkerFactoryTWorker, TModel](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class WorkerFactory
```

The WorkerFactory type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetCachingBehaviorCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_GetCachingBehaviorCore.md) | Override this method to specify the caching behavior of results of a work item. Default is no caching. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetThreadingModelCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_GetThreadingModelCore.md) | Specifies the threading model of the Worker. Override this method to specify a threading model. Default is dedicated thread. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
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
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[Spotfire.Dxp.Framework.ThreadingWorker](T_Spotfire_Dxp_Framework_Threading_Worker.md)T:Spotfire.Dxp.Application.Extension.CustomWorkerFactory{TWorker,TModel}