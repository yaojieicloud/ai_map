# WorkDispatcherTItemSetItems Method

| WorkDispatcherTItemSetItems Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the items to be dispatched. The first item will be dispatched first.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void SetItems( IEnumerable<TItem> workItems )
```

##### Parameters
workItemsType:System.Collections.GenericIEnumerable[TItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)The work items.
## Remarks

---
Items that were in the queue, but are not specified in this call are canceled,

            and items that are specified but have already been dispatched are ignored.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)