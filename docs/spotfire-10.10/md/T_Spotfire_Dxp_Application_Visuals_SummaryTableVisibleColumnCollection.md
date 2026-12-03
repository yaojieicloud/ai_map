# SummaryTableVisibleColumnCollection Class

| SummaryTableVisibleColumnCollection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Collection of columns used in the plot.

            This collection contains the columns visible in a[SummaryTable](T_Spotfire_Dxp_Application_Visuals_SummaryTable.md).

            The collection is synchronized with changes in the underlying data, such

            as remove, add and rename of columns.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.VisualsSummaryTableVisibleColumnCollectionNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [FriendVisibleAttribute(false)] [PersistenceVersionAttribute(2, 0)] public sealed class SummaryTableVisibleColumnCollection : DocumentNode, IEnumerable<SummaryTableVisibleColumn>, IEnumerable
```

The SummaryTableVisibleColumnCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_Count.md) | Gets the number of SummaryTableVisibleColumns in the collection. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ItemInt32](P_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_Item.md) | Returns the SummaryTableVisibleColumn at the given index. |
|   | [ItemString](P_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_Item_1.md) | Returns the SummaryTableVisibleColumn for the data column named columnName. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddNew](M_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_AddNew.md) | Add an existing data column by name. |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_Clear.md) | Clears the collection. |
|   | [Contains(String)](M_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_Contains_1.md) | Checks if columnName is contained in this collection. |
|   | [Contains(SummaryTableVisibleColumn)](M_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_Contains.md) | Determines whether this SummaryTableVisibleColumnCollection contains the specified column. |
|   | [GetEnumerator](M_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_GetEnumerator.md) | Gets an enumerator. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_IndexOf.md) | Returns the index in the collection that the column has. |
|   | [Move](M_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_Move.md) | Move the item at fromIndex to toIndex where both indexes are prior to any insertion and removal operations. |
|   | [Remove(String)](M_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_Remove_1.md) | Removes the column named columnName from the collection if it exists. |
|   | [Remove(SummaryTableVisibleColumn)](M_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_Remove.md) | Removes a column from the collection. |
|   | [RemoveAt](M_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_RemoveAt.md) | Remove the SummaryTableVisibleColumn located at index. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)