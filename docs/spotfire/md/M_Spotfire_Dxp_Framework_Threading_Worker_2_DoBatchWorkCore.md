# WorkerTModel, TItemDoBatchWorkCore Method

| WorkerTModel, TItemDoBatchWorkCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to handle a batch of work items at a time.

            You must call[ReturnItem](M_Spotfire_Dxp_Framework_Threading_WorkItem_ReturnItem.md)for each work item in the batch.

            The default implementation calls[DoWorkCore(TModel, TItem)](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoWorkCore.md)followed by[ReturnItem](M_Spotfire_Dxp_Framework_Threading_WorkItem_ReturnItem.md)for each work item.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void DoBatchWorkCore( IList<TItem> workItems )
```

##### Parameters
workItemsType:System.Collections.GenericIList[TItem](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)List of work items. Always contains at least one item.
## Remarks

---
To access the worker model, callWorkItem.ReadModelon any work item.

            The maximum number of work items received is determined by[MaxBatchSize](P_Spotfire_Dxp_Framework_Threading_Worker_MaxBatchSize.md).

            Override[CreateBatchPredicateCore(TItem)](M_Spotfire_Dxp_Framework_Threading_Worker_2_CreateBatchPredicateCore.md)to control which work items to include in the batch.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkerTModel, TItem Class](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)