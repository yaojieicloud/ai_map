# ApplicationThreadExecuteOnWorkerThread Method (String, WorkerThreadExecutor, ThreadPriority)

| ApplicationThreadExecuteOnWorkerThread Method (String, WorkerThreadExecutor, ThreadPriority) | Spotfire 15.1 API Reference |
| --- | --- |
Considers the specifiedworkerThreadExecutorfor asynchronous execution on a

            worker thread. The executor may also be executed synchronously on the calling thread. In any case

            the thread that executes it will inherit settings from the application thread.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ExecuteOnWorkerThread( string threadName, WorkerThreadExecutor workerThreadExecutor, ThreadPriority threadPriority )
```

##### Parameters
threadNameType:SystemStringThe name to assign to the worker thread. This parameter is ignored if the executor 

            is executed on the calling thread.workerThreadExecutorType:[Spotfire.Dxp.Framework.ApplicationModelWorkerThreadExecutor](T_Spotfire_Dxp_Framework_ApplicationModel_WorkerThreadExecutor.md)The executor that is run on the worker thread or on the 

            calling thread.threadPriorityType:System.ThreadingThreadPriorityThe priority to assign to the worker thread.This parameter is ignored if the executor 

            is executed on the calling thread.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ApplicationThread Class](T_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread.md)ExecuteOnWorkerThread Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)