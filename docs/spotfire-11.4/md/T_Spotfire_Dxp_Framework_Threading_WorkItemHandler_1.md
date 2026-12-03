# WorkItemHandlerTItem Delegate

| WorkItemHandlerTItem Delegate | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Delegate for handling processed work items.

            The handler must call[ReturnItem](M_Spotfire_Dxp_Framework_Threading_WorkItem_ReturnItem.md)when it is finished with the work item.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkItemPushResultHandlerTItem(WorkItemHandlerTItem)](M_Spotfire_Dxp_Framework_Threading_WorkItem_PushResultHandler__1.md)