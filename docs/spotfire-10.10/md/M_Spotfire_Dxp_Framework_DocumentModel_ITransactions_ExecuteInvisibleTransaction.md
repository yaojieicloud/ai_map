# ITransactionsExecuteInvisibleTransaction Method

| ITransactionsExecuteInvisibleTransaction Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Starts an invisible transaction on the document model by executingexecutor.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ITransactions Interface](T_Spotfire_Dxp_Framework_DocumentModel_ITransactions.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)