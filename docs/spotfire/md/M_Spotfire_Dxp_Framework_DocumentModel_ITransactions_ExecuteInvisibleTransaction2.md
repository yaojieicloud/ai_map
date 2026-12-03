# ITransactionsExecuteInvisibleTransaction2 Method

| ITransactionsExecuteInvisibleTransaction2 Method | Spotfire 15.1 API Reference |
| --- | --- |
Starts an invisible transaction on the document model by executingaction.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
void ExecuteInvisibleTransaction2( Action action )
```

##### Parameters
actionType:SystemActionThe delegate to execute.
## Remarks

---
This method starts an invisible transaction on the document model by executingaction. 

            If there is already an ongoing transaction then the transaction is included in the current

            transaction.
All modifications of the document that are performed as a result of the operations performed by action will be recorded in the transaction so that the transaction can be unexecuted if the user requests an undo.

The transaction is invisible in the sense that the user will not see the transaction as an entry on the undo stack. If the user makes an undo then the transaction will be silently unexecuted together with the enclosing visible transaction.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2
## See Also

---

##### Reference
[ITransactions Interface](T_Spotfire_Dxp_Framework_DocumentModel_ITransactions.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)