# WorkDispatcherTItemAddWorkerModelChangedHandler Method

| WorkDispatcherTItemAddWorkerModelChangedHandler Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a handler for the worker model changed event.

            If[AutoCancel](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_AutoCancel.md)istrue, all currently

            dispatched work items are canceled before this event is raised.

            The callee would typically invalidate any stored work results,

            and dispatch new work items when needed.

            The event can be raised on any thread.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)