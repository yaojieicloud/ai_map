# ITransactionsBeginAggregatedTransaction Method

| ITransactionsBeginAggregatedTransaction Method | Spotfire 15.1 API Reference |
| --- | --- |
Begins an aggregated transaction.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
AggregatedTransactionHandle BeginAggregatedTransaction()
```

##### Return Value
Type:[AggregatedTransactionHandle](T_Spotfire_Dxp_Framework_DocumentModel_AggregatedTransactionHandle.md)An aggregated transaction handle.
## Remarks

---
Aggregated transactions provides the functionality to aggregate transactions which needs

            to be separate transactions while first executed but which should be unexecuted

            as one transaction at undo and redo.
It also provides rollback of the transaction. This can be used to implement cancel on modal dialogs.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ITransactions Interface](T_Spotfire_Dxp_Framework_DocumentModel_ITransactions.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)