# ITransactionsBeginAggregatedTransaction Method

| ITransactionsBeginAggregatedTransaction Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Begins an aggregated transaction.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ITransactions Interface](T_Spotfire_Dxp_Framework_DocumentModel_ITransactions.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)