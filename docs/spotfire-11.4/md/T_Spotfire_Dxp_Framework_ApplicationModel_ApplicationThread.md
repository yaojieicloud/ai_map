# ApplicationThread Class

| ApplicationThread Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This class enables pieces of code to 
            be synchronously executed on the main application thread. This is
            required if the document is to be accessed from any
            other thread.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelApplicationThreadNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract class ApplicationThread
```

The ApplicationThread type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [ExecuteOnWorkerThread(String, WorkerThreadExecutor)](M_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread_ExecuteOnWorkerThread.md) | Considers the specified workerThreadExecutor for asynchronous execution on a worker thread. The executor may also be executed synchronously on the calling thread. In any case the thread that executes it will inherit settings from the application thread. |
|   | [ExecuteOnWorkerThread(String, WorkerThreadExecutor, ThreadPriority)](M_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread_ExecuteOnWorkerThread_1.md) | Considers the specified workerThreadExecutor for asynchronous execution on a worker thread. The executor may also be executed synchronously on the calling thread. In any case the thread that executes it will inherit settings from the application thread. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Invoke](M_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread_Invoke.md) | Synchronously executes the specified delegate on the main application thread. |
|   | [InvokeAsynchronously](M_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread_InvokeAsynchronously.md) | Asynchronously executes the specified delegate on the main application thread. |
|   | [InvokeEnqueued](M_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread_InvokeEnqueued.md) | Called when an invoke to the application thread is enqueued. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [modalOperationLock](F_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread_modalOperationLock.md) | Lock around the modal operation thread variable. |
Top
## Remarks

---
An instance of this class is available as a service on the application.
            To obtain the object ApplicationThread object, call GetService on any document node 
            attached to the document or get it from the Services property on the application object.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)