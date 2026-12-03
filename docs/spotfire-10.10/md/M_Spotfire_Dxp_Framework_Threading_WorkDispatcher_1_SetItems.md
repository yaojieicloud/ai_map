# WorkDispatcherTItemSetItems Method

| WorkDispatcherTItemSetItems Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the items to be dispatched. The first item will be dispatched first.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)