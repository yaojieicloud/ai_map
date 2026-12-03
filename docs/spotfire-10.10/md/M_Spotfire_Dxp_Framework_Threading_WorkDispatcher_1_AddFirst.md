# WorkDispatcherTItemAddFirst Method

| WorkDispatcherTItemAddFirst Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds the item to the front of the queue.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void AddFirst( TItem workItem )
```

##### Parameters
workItemType:[TItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)The work item.
## Remarks

---
If the item was already in the queue, it will simply move to the front.

            If the item has already been dispatched, this call does nothing.

            The item should have at least one work item handler.

            This method cannot be called during a transaction.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkItemPushResultHandlerTItem(WorkItemHandlerTItem)](M_Spotfire_Dxp_Framework_Threading_WorkItem_PushResultHandler__1.md)[Spotfire.Dxp.Framework.ThreadingWorkItemHandlerTItem](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md)