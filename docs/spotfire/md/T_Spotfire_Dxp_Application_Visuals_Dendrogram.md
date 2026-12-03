# Dendrogram Class

| Dendrogram Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the dendrogram and hierarchical clustering settings used in the[HeatMap](T_Spotfire_Dxp_Application_Visuals_HeatMap.md).
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.VisualsDendrogramNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(56, 0)] public sealed class Dendrogram : DocumentNode
```

The Dendrogram type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ClusteringSettings](P_Spotfire_Dxp_Application_Visuals_Dendrogram_ClusteringSettings.md) | Gets or sets the clustering settings. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataTableReference](P_Spotfire_Dxp_Application_Visuals_Dendrogram_DataTableReference.md) | Gets or sets the data table reference. |
|   | [Dock](P_Spotfire_Dxp_Application_Visuals_Dendrogram_Dock.md) | Gets or sets the docking of the dendrogram area. |
|   | [EmptyValueReplacement](P_Spotfire_Dxp_Application_Visuals_Dendrogram_EmptyValueReplacement.md) | Gets or sets the empty value replacement. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LegendItem](P_Spotfire_Dxp_Application_Visuals_Dendrogram_LegendItem.md) | Gets the dendrogram legend item. |
|   | [ManualUpdate](P_Spotfire_Dxp_Application_Visuals_Dendrogram_ManualUpdate.md) | Gets or sets a value indicating whether clustering needs to be manually updated. |
|   | [Normalization](P_Spotfire_Dxp_Application_Visuals_Dendrogram_Normalization.md) | Gets or sets the normalization. The normalization may be set to null. |
|   | [PruningColorA](P_Spotfire_Dxp_Application_Visuals_Dendrogram_PruningColorA.md) | Gets or sets the first of two alternating colors used to indicate clusters in the dendrogram. |
|   | [PruningColorB](P_Spotfire_Dxp_Application_Visuals_Dendrogram_PruningColorB.md) | Gets or sets the second of two alternating colors used to indicate clusters in the dendrogram. |
|   | [PruningLevel](P_Spotfire_Dxp_Application_Visuals_Dendrogram_PruningLevel.md) | Gets or sets the pruning level for the dendrogram. This is the minimum number of values in the prune column. |
|   | [PruningLineColor](P_Spotfire_Dxp_Application_Visuals_Dendrogram_PruningLineColor.md) | Gets or sets the color used for drawing the pruning line in the dendrogram. |
|   | [ShowPruningLine](P_Spotfire_Dxp_Application_Visuals_Dendrogram_ShowPruningLine.md) | Gets or sets a value indicating whether the pruning line is visible in the dendrogram. |
|   | [Span](P_Spotfire_Dxp_Application_Visuals_Dendrogram_Span.md) | Gets or sets the span of the dendrogram area. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [UseDataTable](P_Spotfire_Dxp_Application_Visuals_Dendrogram_UseDataTable.md) | Gets or sets a value indicating whether or not to use the DataTable in DataTableReference as dendrogram. |
|   | [Visible](P_Spotfire_Dxp_Application_Visuals_Dendrogram_Visible.md) | Gets or sets a value indicating whether to show dendrogram. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetData](M_Spotfire_Dxp_Application_Visuals_Dendrogram_GetData.md) | Return the dendrogram data as a DataRowReader. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [Update](M_Spotfire_Dxp_Application_Visuals_Dendrogram_Update.md) | Updates the row clustering. |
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