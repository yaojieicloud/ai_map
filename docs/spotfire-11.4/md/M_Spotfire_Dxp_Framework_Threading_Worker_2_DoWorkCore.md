# WorkerTModel, TItemDoWorkCore Method

| WorkerTModel, TItemDoWorkCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to handle a single work item at a time.

            This method is called byDoBatchWorkCore.

            The default implementation does nothing.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkerTModel, TItem Class](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkerTModel, TItemDoBatchWorkCore(IListTItem)](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoBatchWorkCore.md)