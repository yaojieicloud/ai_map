# WorkItemPushResultHandlerTItem Method

| WorkItemPushResultHandlerTItem Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a result handler to the top of the stack of result handlers.

            The handler must call[ReturnItem](M_Spotfire_Dxp_Framework_Threading_WorkItem_ReturnItem.md)when it is finished with the work item.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)