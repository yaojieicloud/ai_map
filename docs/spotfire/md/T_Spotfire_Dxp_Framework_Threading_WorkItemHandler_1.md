# WorkItemHandlerTItem Delegate

| WorkItemHandlerTItem Delegate | Spotfire 15.1 API Reference |
| --- | --- |
Delegate for handling processed work items.

            The handler must call[ReturnItem](M_Spotfire_Dxp_Framework_Threading_WorkItem_ReturnItem.md)when it is finished with the work item.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public delegate void WorkItemHandler<TItem>( TItem workItem ) where TItem : WorkItem
```

##### Parameters
workItemType:TItemProcessed work item.
##### Type Parameters
TItemWork item type.
## Examples

---
The following example shows how ReturnItem can be used to synchronize with

            the application thread.C#
```csharp
WorkItemHandler<WorkItem> workItemHandler = delegate(WorkItem workItem) { AnalysisServices.GetService<ApplicationThread>().InvokeAsynchronously(delegate() { try { if (workItem.IsResultValid && !workItem.IsCanceled) { // do something to the document. } } finally { // Tell threading framework that your work item handler is done. workItem.ReturnItem(); } }); };
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkItemPushResultHandlerTItem(WorkItemHandlerTItem)](M_Spotfire_Dxp_Framework_Threading_WorkItem_PushResultHandler__1.md)