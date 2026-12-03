# WorkDispatcherTItemCancel Method (IEnumerableTItem)

| WorkDispatcherTItemCancel Method (IEnumerableTItem) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Cancel the specified work items.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkDispatcherTItem Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)Cancel Overload[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)