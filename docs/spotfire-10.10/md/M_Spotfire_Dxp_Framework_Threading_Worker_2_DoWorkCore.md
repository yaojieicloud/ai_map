# WorkerTModel, TItemDoWorkCore Method

| WorkerTModel, TItemDoWorkCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to handle a single work item at a time.

            This method is called byDoBatchWorkCore.

            The default implementation does nothing.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual void DoWorkCore( TModel model, TItem workItem )
```

##### Parameters
modelType:[TModel](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)Worker model. Can benull.workItemType:[TItem](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)Work item.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkerTModel, TItem Class](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkerTModel, TItemDoBatchWorkCore(IListTItem)](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoBatchWorkCore.md)