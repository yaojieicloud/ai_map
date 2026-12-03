# TablePlotVisibleColumnCollection Class

| TablePlotVisibleColumnCollection Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Represents the columns included in a Table plot.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsTablePlotColumnCollection](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md)[TablePlotVisibleColumn](T_Spotfire_Dxp_Application_Visuals_TablePlotVisibleColumn.md)Spotfire.Dxp.Application.VisualsTablePlotVisibleColumnCollectionNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] [ObsoleteAttribute("Use TableColumnCollection instead")] public sealed class TablePlotVisibleColumnCollection : TablePlotColumnCollection<TablePlotVisibleColumn>, IEnumerable<TablePlotVisibleColumn>, IEnumerable
```

The TablePlotVisibleColumnCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_Count.md) | Gets the number of TablePlotVisibleColumns in the collection.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Item](P_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_Item.md) | Returns the TablePlotColumn named columnName.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add](M_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_Add.md) | Adds a TablePlotColumn representing the DataColumn named columnName in the DataTable that this TablePlotColumnCollection works on.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | [AddRange](M_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_AddRange.md) | Adds a TablePlotColumn for each column in columnNames.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_Clear.md) | Removes all TablePlotColumns from this collection.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | [Contains](M_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_Contains.md) | Checks if columnName is contained in this collection.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetEnumerator](M_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_GetEnumerator.md) | Gets an enumerator.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_IndexOf.md) | Returns the index in the collection that the columnName has.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | [Insert](M_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_Insert.md) | Creates a new TablePlotColumn from columnName and inserts it in the collection at the given index.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | [Move](M_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_Move.md) | Move the item at fromIndex to toIndex where both indexes are prior to any insertion and removal operations.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | [Remove](M_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_Remove.md) | Removes the column named columnName from the collection if it exists.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | [RemoveAt](M_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_RemoveAt.md) | Remove the TablePlotColumn located at index.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection.(Inherited from[TablePlotColumnCollectionT](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md).) |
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
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)