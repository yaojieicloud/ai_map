# TablePlotVisibleColumnCollection Class

| TablePlotVisibleColumnCollection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Represents the columns included in a Table plot.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsTablePlotColumnCollection](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md)[TablePlotVisibleColumn](T_Spotfire_Dxp_Application_Visuals_TablePlotVisibleColumn.md)Spotfire.Dxp.Application.VisualsTablePlotVisibleColumnCollectionNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Version Information

---

##### 
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)