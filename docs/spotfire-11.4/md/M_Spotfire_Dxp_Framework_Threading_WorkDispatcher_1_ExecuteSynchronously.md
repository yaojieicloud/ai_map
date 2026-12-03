# WorkDispatcherTItemExecuteSynchronously Method

| WorkDispatcherTItemExecuteSynchronously Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Executes the item synchronously. 

            This method is suitable when forced to execute 

            items one by one and access the result synchronously.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void ExecuteSynchronously( TItem workItem, WorkItemHandler<TItem> resultHandler )
```

##### Parameters
workItemType:[TItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)The work item.resultHandlerType:[Spotfire.Dxp.Framework.ThreadingWorkItemHandler](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md)[TItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)The result handler.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the item already has been added to a dispatcher, including this dispatcher. |

## Remarks

---

- Access to the processed workItem shall be made in the resultHandler. The handler may be run on any thread. Since it is a work item handler, the work item can be passed to the application thread asynchronously as long as M:WorkItem.ReturnItem is not called. After that, the work item may have been disposed.
- Different from AddFirst(TItem) and AddLast(TItem), instance equal work items cannot be added twice.
This method cannot be called during a transaction.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[Spotfire.Dxp.Framework.ThreadingWorkItemHandlerTItem](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md)