# WorkDispatcherTItemAddWorkerModelChangedHandler Method

| WorkDispatcherTItemAddWorkerModelChangedHandler Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a handler for the worker model changed event.

            If[AutoCancel](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_AutoCancel.md)istrue, all currently

            dispatched work items are canceled before this event is raised.

            The callee would typically invalidate any stored work results,

            and dispatch new work items when needed.

            The event can be raised on any thread.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void AddWorkerModelChangedHandler( WorkerModelChangedHandler<TItem> handler )
```

##### Parameters
handlerType:[Spotfire.Dxp.Framework.ThreadingWorkerModelChangedHandler](T_Spotfire_Dxp_Framework_Threading_WorkerModelChangedHandler_1.md)[TItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)The handler.
## Remarks

---
The event is raised on the application thread.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)