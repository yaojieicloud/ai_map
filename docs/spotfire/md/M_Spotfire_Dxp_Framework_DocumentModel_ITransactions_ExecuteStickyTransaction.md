# ITransactionsExecuteStickyTransaction Method

| ITransactionsExecuteStickyTransaction Method | Spotfire 15.1 API Reference |
| --- | --- |
Starts a sticky transaction on the document model by executingexecutor.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
void ExecuteStickyTransaction( Guid guid, Executor executor )
```

##### Parameters
guidType:SystemGuidThe id which identifies the transactions which should stick together.executorType:[Spotfire.Dxp.Framework.DocumentModelExecutor](T_Spotfire_Dxp_Framework_DocumentModel_Executor.md)The delegate to execute.
## Remarks

---
This method starts a sticky transaction on the document model by executingexecutor. 

            If there is already an ongoing transaction then the transaction is included in the current

            transaction.
All modifications of the document that are performed as a result of the operations performed by executor will be recorded in the transaction so that the transaction can be unexecuted if the user requests an undo.

Sticky transactions should be used to implement undo of for example sliders. When you move a slider such as the range slider in the filter panel it makes a modification of the document and this modification should immediately be reflected in the user interface. However there should only be one entry on the undo stack so that the entire drag of the slider can be undone by pressing undo once.

To implement this behaviour the slider should generate a Guid and use it as a parameter to one sticky transactions for each modification.

The transactions are sticky in the sense that consecutive sticky transactions with the same Guid will yield a common entry on the undo stack. If any other transaction is executed it will create an independent entry which will break up the sequence of sticky transactions.

A sequence of sticky transactions is similar to an aggregated transaction in the sense that both will yield only one entry on the undo stack. However it is more robust to use sticky transactions if it is difficult to decide when an aggregated transaction should be committed.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ITransactions Interface](T_Spotfire_Dxp_Framework_DocumentModel_ITransactions.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)