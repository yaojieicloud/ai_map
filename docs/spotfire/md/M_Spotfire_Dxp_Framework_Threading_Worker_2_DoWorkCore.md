# WorkerTModel, TItemDoWorkCore Method

| WorkerTModel, TItemDoWorkCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to handle a single work item at a time.

            This method is called byDoBatchWorkCore.

            The default implementation does nothing.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkerTModel, TItem Class](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkerTModel, TItemDoBatchWorkCore(IListTItem)](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoBatchWorkCore.md)