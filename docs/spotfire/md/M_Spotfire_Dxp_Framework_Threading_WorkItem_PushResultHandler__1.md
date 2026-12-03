# WorkItemPushResultHandlerTItem Method

| WorkItemPushResultHandlerTItem Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a result handler to the top of the stack of result handlers.

            The handler must call[ReturnItem](M_Spotfire_Dxp_Framework_Threading_WorkItem_ReturnItem.md)when it is finished with the work item.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void PushResultHandler<TItem>( WorkItemHandler<TItem> handler ) where TItem : WorkItem
```

##### Parameters
handlerType:[Spotfire.Dxp.Framework.ThreadingWorkItemHandler](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md)TItemThe handler.
##### Type Parameters
TItemThe type of the item.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)