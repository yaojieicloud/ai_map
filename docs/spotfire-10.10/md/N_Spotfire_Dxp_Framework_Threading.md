# Spotfire.Dxp.Framework.Threading Namespace

| Spotfire.Dxp.Framework.Threading Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Framework.Threadingnamespace contains classes used to create jobs and work items that are retrieved on background threads.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [CacheableObject](T_Spotfire_Dxp_Framework_Threading_CacheableObject.md) | A class that carries a cachable object. |
|   | [CachingBehavior](T_Spotfire_Dxp_Framework_Threading_CachingBehavior.md) | The caching behavior for ImmutableResult given the WorkerFactory. |
|   | [SafeMonitor](T_Spotfire_Dxp_Framework_Threading_SafeMonitor.md) | This class encapsulates the complexity around handling Monitor.Enter / Monitor.Wait when called on the UI-thread on Vista; the thread can be hi-jacked and messages will be pumped (including WM_PAINT) which potentially can cause deadlocks. This class keeps track of the UI thread and handles calls to Enter and Wait in a safe way. |
|   | [ThreadingModel](T_Spotfire_Dxp_Framework_Threading_ThreadingModel.md) | Specifies the threading model for a Worker. |
|   | [WorkDispatcher](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md) | Base class for typed work dispatchers. |
|   | [WorkDispatcherTItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md) | Allows work items to be queued and sent to a worker for processing. A work dispatcher is created by the work manager service. |
|   | [Worker](T_Spotfire_Dxp_Framework_Threading_Worker.md) | Base class for workers. A worker processes work items on a background thread. To create a custom worker, inherit from CustomWorker. |
|   | [WorkerTModel, TItem](T_Spotfire_Dxp_Framework_Threading_Worker_2.md) | Generic base class for workers. To create a custom worker, inherit from CustomWorker and implement either DoWorkCore or DoBatchWorkCore |
|   | [WorkerFactory](T_Spotfire_Dxp_Framework_Threading_WorkerFactory.md) | Base class for all factory classes that create Worker instances. To create a custom worker factory, inherit from CustomWorkerFactory. |
|   | [WorkerFactoryTWorker, TModel](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md) | Template base class for all factory classes that create Worker instances. |
|   | [WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md) | Base class for work items. Inherit from this class to declare custom worker input and result properties. |
|   | [WorkManager](T_Spotfire_Dxp_Framework_Threading_WorkManager.md) | Manages workers and work dispatchers. It is available as a global service. |

## Delegates

---

|   | Delegate | Description |
| --- | --- | --- |
|   | [SafeMonitorWaitUntilFalseComputer](T_Spotfire_Dxp_Framework_Threading_SafeMonitor_WaitUntilFalseComputer.md) | Used for determining the condition for waiting on a Monitor. Shall return false when the condition is satisfied and the calling thread should stop waiting. |
|   | [WorkerModelChangedHandlerTItem](T_Spotfire_Dxp_Framework_Threading_WorkerModelChangedHandler_1.md) | Delegate for handling worker model changed events. |
|   | [WorkItemHandlerTItem](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md) | Delegate for handling processed work items. The handler must call ReturnItem when it is finished with the work item. |
