# ITransactions Interface

| ITransactions Interface | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Declares methods for executing transactions on the document.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)