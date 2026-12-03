# WorkDispatcherTItemAddFirst Method

| WorkDispatcherTItemAddFirst Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds the item to the front of the queue.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkItemPushResultHandlerTItem(WorkItemHandlerTItem)](M_Spotfire_Dxp_Framework_Threading_WorkItem_PushResultHandler__1.md)[Spotfire.Dxp.Framework.ThreadingWorkItemHandlerTItem](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md)