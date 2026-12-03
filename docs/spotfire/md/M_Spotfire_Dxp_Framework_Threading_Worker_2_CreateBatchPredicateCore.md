# WorkerTModel, TItemCreateBatchPredicateCore Method

| WorkerTModel, TItemCreateBatchPredicateCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override to customize how work items are selected for batch work.

            The default implementation returnsnull, which selects all work items.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual Predicate<TItem> CreateBatchPredicateCore( TItem firstWorkItem )
```

##### Parameters
firstWorkItemType:[TItem](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)The first work item already included in the batch.
##### Return Value
Type:Predicate[TItem](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)A predicate that shall returntruefor work items to be included in the batch.
## Remarks

---
The predicate is called at mostMaxBatchSize - 1times, and only for work items that

            have the same model generation asfirstWorkItem.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkerTModel, TItem Class](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)