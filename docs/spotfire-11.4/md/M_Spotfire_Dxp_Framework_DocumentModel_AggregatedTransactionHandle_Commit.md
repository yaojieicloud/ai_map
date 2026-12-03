# AggregatedTransactionHandleCommit Method

| AggregatedTransactionHandleCommit Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Commits the aggregated transaction. If this is the outermost aggregated

            transaction, an entry on the undo stack is created.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Commit()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the aggregated transaction is not open. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AggregatedTransactionHandle Class](T_Spotfire_Dxp_Framework_DocumentModel_AggregatedTransactionHandle.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)