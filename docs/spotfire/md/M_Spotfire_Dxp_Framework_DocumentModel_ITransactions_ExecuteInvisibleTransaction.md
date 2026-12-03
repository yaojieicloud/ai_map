# ITransactionsExecuteInvisibleTransaction Method

| ITransactionsExecuteInvisibleTransaction Method | Spotfire 15.1 API Reference |
| --- | --- |
Starts an invisible transaction on the document model by executingexecutor.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
void ExecuteInvisibleTransaction( Executor executor )
```

##### Parameters
executorType:[Spotfire.Dxp.Framework.DocumentModelExecutor](T_Spotfire_Dxp_Framework_DocumentModel_Executor.md)The delegate to execute.
## Remarks

---
This method starts an invisible transaction on the document model by executingexecutor. 

            If there is already an ongoing transaction then the transaction is included in the current

            transaction.
All modifications of the document that are performed as a result of the operations performed by executor will be recorded in the transaction so that the transaction can be unexecuted if the user requests an undo.

The transaction is invisible in the sense that the user will not see the transaction as an entry on the undo stack. If the user makes an undo then the transaction will be silently unexecuted together with the enclosing visible transaction.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ITransactions Interface](T_Spotfire_Dxp_Framework_DocumentModel_ITransactions.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)