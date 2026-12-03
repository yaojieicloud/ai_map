# WorkDispatcherTItemAddWorkerModelChangedHandler Method

| WorkDispatcherTItemAddWorkerModelChangedHandler Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a handler for the worker model changed event.

            If[AutoCancel](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_AutoCancel.md)istrue, all currently

            dispatched work items are canceled before this event is raised.

            The callee would typically invalidate any stored work results,

            and dispatch new work items when needed.

            The event can be raised on any thread.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)