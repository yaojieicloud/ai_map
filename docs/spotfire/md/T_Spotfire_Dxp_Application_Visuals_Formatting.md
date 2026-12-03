# Formatting Class

| Formatting Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents formatting settings to be used when rendered. The settings can contain

            formatters for between 0 and 8 data types, namely Integer, Real, Currency, DateTime, LongInteger, 

            SingleReal, TimeSpan and Boolean.

            In addition, for each data type a specific formatter can be set for a category or column,

            specified by a[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md). This is referred to as "indexed".
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.VisualsFormattingNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(7, 0)] public sealed class Formatting : DocumentNode
```

The Formatting type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [BooleanFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_BooleanFormatter.md) | Gets or sets the TimeSpanFormatter used for the data type TimeSpan. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CurrencyFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_CurrencyFormatter.md) | Gets or sets the NumberFormatter used for the data type Currency. |
|   | [DateTimeFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_DateTimeFormatter.md) | Gets or sets the DateTimeFormatter used for the data types Date, Time and DateTime. |
|   | [IndexedBooleanFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_IndexedBooleanFormatter.md) | Gets the indexed BooleanFormatter used for the data type Boolean. |
|   | [IndexedCurrencyFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_IndexedCurrencyFormatter.md) | Gets the indexed NumberFormatter used for the data type Currency. |
|   | [IndexedDateTimeFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_IndexedDateTimeFormatter.md) | Gets the indexed DateTimeFormatter used for the data types Date, Time and DateTime. |
|   | [IndexedIntegerFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_IndexedIntegerFormatter.md) | Gets the indexed NumberFormatter used for the data type Integer. |
|   | [IndexedLongIntegerFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_IndexedLongIntegerFormatter.md) | Gets the indexed NumberFormatter used for the data type LongInteger. |
|   | [IndexedRealFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_IndexedRealFormatter.md) | Gets the indexed NumberFormatter used for the data type Real. |
|   | [IndexedSingleRealFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_IndexedSingleRealFormatter.md) | Gets the indexed NumberFormatter used for the data type SingleReal. |
|   | [IndexedTimeSpanFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_IndexedTimeSpanFormatter.md) | Gets the indexed TimeSpanFormatter used for the data type TimeSpan. |
|   | [IntegerFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_IntegerFormatter.md) | Gets or sets the NumberFormatter used for the data type Integer. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LongIntegerFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_LongIntegerFormatter.md) | Gets or sets the NumberFormatter used for the data type LongInteger. |
|   | [RealFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_RealFormatter.md) | Gets or sets the NumberFormatter used for the data type Real. |
|   | [SingleRealFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_SingleRealFormatter.md) | Gets or sets the NumberFormatter used for the data type SingleReal. |
|   | [TimeSpanFormatter](P_Spotfire_Dxp_Application_Visuals_Formatting_TimeSpanFormatter.md) | Gets or sets the TimeSpanFormatter used for the data type TimeSpan. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_Formatting_Clear.md) | Clears all formatting settings for all data types, non-indexed as well as indexed. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [INodeContextGetAncestorT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetAncestor__1.md) | Implements GetAncestorT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextGetServiceT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetService__1.md) | Implements GetServiceT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextIsDescendantOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_IsDescendantOf.md) | Implements IsDescendantOf(DocumentNode).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsBeginAggregatedTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_BeginAggregatedTransaction.md) | Implements BeginAggregatedTransaction.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction.md) | Implements ExecuteInvisibleTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction2.md) | Implements ExecuteInvisibleTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction2.md) | Implements ExecuteStickyTransaction(Guid, Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction2.md) | Implements ExecuteTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)