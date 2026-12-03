# ITransactionsBeginAggregatedTransaction Method

| ITransactionsBeginAggregatedTransaction Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Begins an aggregated transaction.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ITransactions Interface](T_Spotfire_Dxp_Framework_DocumentModel_ITransactions.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)