# WorkItemPushResultHandlerTItem Method

| WorkItemPushResultHandlerTItem Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a result handler to the top of the stack of result handlers.

            The handler must call[ReturnItem](M_Spotfire_Dxp_Framework_Threading_WorkItem_ReturnItem.md)when it is finished with the work item.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)