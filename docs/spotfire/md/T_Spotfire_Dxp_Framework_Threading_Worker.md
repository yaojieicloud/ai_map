# Worker Class

| Worker Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for workers.

            A worker processes work items on a background thread.

            To create a custom worker, inherit fromCustomWorker.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ThreadingWorker[Spotfire.Dxp.Framework.ThreadingWorkerTModel, TItem](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class Worker
```

The Worker type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [MaxBatchSize](P_Spotfire_Dxp_Framework_Threading_Worker_MaxBatchSize.md) | Gets or sets the maximum batch size. The default value is 1. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Framework_Threading_Worker_Dispose.md) | Override this method to clean up resources. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)T:Spotfire.Dxp.Application.Extension.CustomWorker{TModel,TItem}[Spotfire.Dxp.Framework.ThreadingWorkDispatcherTItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.ThreadingWorkManager](T_Spotfire_Dxp_Framework_Threading_WorkManager.md)[Spotfire.Dxp.Framework.ThreadingWorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)