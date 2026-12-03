# VisualizationSubsetCollection Class

| VisualizationSubsetCollection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a collection of subsets that can be visualized next to each other in a visualization.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.VisualsVisualizationSubsetCollectionNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(12, 0)] public sealed class VisualizationSubsetCollection : DocumentNode, IEnumerable<VisualizationSubset>, IEnumerable
```

The VisualizationSubsetCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [All](P_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_All.md) | Gets the subset referring to all data. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_Count.md) | Gets the number of items in this instance. |
|   | [Default](P_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_Default.md) | Gets the subset referring to the default filtering in the visualization. |
|   | [DefaultComplement](P_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_DefaultComplement.md) | Gets the subset referring to the complement of the default filtering in the visualization. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Item](P_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_Item.md) | Gets the subset at the specified index. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddDataSelection](M_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_AddDataSelection.md) | Adds a new subset based on a data selection. |
|   | [AddWhereClauseExpression](M_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_AddWhereClauseExpression.md) | Adds a subset based on a where clause expression. |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_Clear.md) | Removes all items but the default ones from this instance. |
|   | [Contains](M_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_Contains.md) | Determines whether this collection contains a specific value. |
|   | [GetEnumerator](M_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_IndexOf.md) | Determines the index of a specific item. |
|   | [Move](M_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_Move.md) | Moves the item at the specified index to a new location in the collection. |
|   | [Remove](M_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_Remove.md) | Removes the occurrence of the specified subset from this instance. |
|   | [RemoveAt](M_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_RemoveAt.md) | Removes the item at the specified index. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Application_Visuals_VisualizationSubsetCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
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