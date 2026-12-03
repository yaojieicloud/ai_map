# WorkDispatcherTItemCancel Method (IEnumerableTItem)

| WorkDispatcherTItemCancel Method (IEnumerableTItem) | Spotfire 15.1 API Reference |
| --- | --- |
Cancel the specified work items.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Cancel( IEnumerable<TItem> workItems )
```

##### Parameters
workItemsType:System.Collections.GenericIEnumerable[TItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)The work items to cancel.
## Remarks

---
Note that the work items may still be processed by the worker.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)Cancel Overload[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)