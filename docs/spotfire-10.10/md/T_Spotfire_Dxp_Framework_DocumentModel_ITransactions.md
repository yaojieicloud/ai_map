# ITransactions Interface

| ITransactions Interface | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Declares methods for executing transactions on the document.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | [ExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Starts a sticky transaction on the document model by executing executor. |
|   | [ExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Starts a transaction on the document model by executing executor. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)