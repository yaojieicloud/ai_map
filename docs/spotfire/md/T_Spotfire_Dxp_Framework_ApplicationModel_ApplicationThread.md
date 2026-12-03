# ApplicationThread Class

| ApplicationThread Class | Spotfire 15.1 API Reference |
| --- | --- |
This class enables pieces of code to 
            be synchronously executed on the main application thread. This is
            required if the document is to be accessed from any
            other thread.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelApplicationThreadNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [ExecuteOnWorkerThread(String, WorkerThreadExecutor)](M_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread_ExecuteOnWorkerThread.md) | Considers the specified workerThreadExecutor for asynchronous execution on a worker thread. The executor may also be executed synchronously on the calling thread. In any case the thread that executes it will inherit settings from the application thread. |
|   | [ExecuteOnWorkerThread(String, WorkerThreadExecutor, ThreadPriority)](M_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread_ExecuteOnWorkerThread_1.md) | Considers the specified workerThreadExecutor for asynchronous execution on a worker thread. The executor may also be executed synchronously on the calling thread. In any case the thread that executes it will inherit settings from the application thread. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)