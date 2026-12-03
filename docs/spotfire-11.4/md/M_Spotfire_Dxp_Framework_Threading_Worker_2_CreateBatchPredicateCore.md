# WorkerTModel, TItemCreateBatchPredicateCore Method

| WorkerTModel, TItemCreateBatchPredicateCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override to customize how work items are selected for batch work.

            The default implementation returnsnull, which selects all work items.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkerTModel, TItem Class](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)