# WorkDispatcherTItemRemoveWorkerModelChangedHandler Method

| WorkDispatcherTItemRemoveWorkerModelChangedHandler Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes a handler for the worker model changed event.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void RemoveWorkerModelChangedHandler( WorkerModelChangedHandler<TItem> handler )
```

##### Parameters
handlerType:[Spotfire.Dxp.Framework.ThreadingWorkerModelChangedHandler](T_Spotfire_Dxp_Framework_Threading_WorkerModelChangedHandler_1.md)[TItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)The handler.
## Remarks

---
If the handler has not been added, the method does nothing.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)