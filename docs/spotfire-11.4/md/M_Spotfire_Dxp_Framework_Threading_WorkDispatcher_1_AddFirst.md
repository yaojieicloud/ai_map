# WorkDispatcherTItemAddFirst Method

| WorkDispatcherTItemAddFirst Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds the item to the front of the queue.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkItemPushResultHandlerTItem(WorkItemHandlerTItem)](M_Spotfire_Dxp_Framework_Threading_WorkItem_PushResultHandler__1.md)[Spotfire.Dxp.Framework.ThreadingWorkItemHandlerTItem](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md)