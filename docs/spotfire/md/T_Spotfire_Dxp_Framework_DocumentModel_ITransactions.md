# ITransactions Interface

| ITransactions Interface | Spotfire 15.1 API Reference |
| --- | --- |
Declares methods for executing transactions on the document.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public interface ITransactions
```

The ITransactions type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [BeginAggregatedTransaction](M_Spotfire_Dxp_Framework_DocumentModel_ITransactions_BeginAggregatedTransaction.md) | Begins an aggregated transaction. |
|   | [ExecuteInvisibleTransaction](M_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction.md) | Starts an invisible transaction on the document model by executing executor. |
|   | [ExecuteInvisibleTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction2.md) | Starts an invisible transaction on the document model by executing action. |
|   | [ExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Starts a sticky transaction on the document model by executing executor. |
|   | [ExecuteStickyTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction2.md) | Starts a sticky transaction on the document model by executing action. |
|   | [ExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Starts a transaction on the document model by executing executor. |
|   | [ExecuteTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction2.md) | Starts a transaction on the document model by executing action. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)