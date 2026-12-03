# AggregatedTransactionHandle Class

| AggregatedTransactionHandle Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
A handle to an aggregated transaction.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.DocumentModelAggregatedTransactionHandleNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public sealed class AggregatedTransactionHandle : IDisposable
```

The AggregatedTransactionHandle type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Commit](M_Spotfire_Dxp_Framework_DocumentModel_AggregatedTransactionHandle_Commit.md) | Commits the aggregated transaction. If this is the outermost aggregated transaction, an entry on the undo stack is created. |
|   | [Dispose](M_Spotfire_Dxp_Framework_DocumentModel_AggregatedTransactionHandle_Dispose.md) | Disposes the transaction handle. This will rollback the transaction if it has not previously been committed. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Rollback](M_Spotfire_Dxp_Framework_DocumentModel_AggregatedTransactionHandle_Rollback.md) | Rollbacks the aggregated transaction. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Aggregated transactions provides the functionality to aggregate transactions which needs

            to be separate transactions while first executed but which should be unexecuted

            as one transaction at undo and redo.

            

            It also provides rollback of the transaction. This can be used to implement cancel

            on modal dialogs.

            

            If the handle is not committed before being disposed, it will rollback the transaction.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)[ITransactionsBeginAggregatedTransaction](M_Spotfire_Dxp_Framework_DocumentModel_ITransactions_BeginAggregatedTransaction.md)[AggregatedTransactionHandleCommit](M_Spotfire_Dxp_Framework_DocumentModel_AggregatedTransactionHandle_Commit.md)[AggregatedTransactionHandleRollback](M_Spotfire_Dxp_Framework_DocumentModel_AggregatedTransactionHandle_Rollback.md)