# VisualizationData Class

| VisualizationData Class | Spotfire 15.1 API Reference |
| --- | --- |
Visualization data.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.VisualsVisualizationDataNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(36, 0)] public sealed class VisualizationData : DocumentNode
```

The VisualizationData type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataTableLegendItem](P_Spotfire_Dxp_Application_Visuals_VisualizationData_DataTableLegendItem.md) | Gets the legend item for the data table. |
|   | [DataTableReference](P_Spotfire_Dxp_Application_Visuals_VisualizationData_DataTableReference.md) | Gets or sets the data table reference. |
|   | [Filterings](P_Spotfire_Dxp_Application_Visuals_VisualizationData_Filterings.md) | A collection of auxilliary selections to filter the visualization data by. |
|   | [FilteringsLegendItem](P_Spotfire_Dxp_Application_Visuals_VisualizationData_FilteringsLegendItem.md) | Gets the legend item for the filterings. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LimitingMarkingsEmptyBehavior](P_Spotfire_Dxp_Application_Visuals_VisualizationData_LimitingMarkingsEmptyBehavior.md) | Gets or sets the behavior for when the limiting markings are empty. |
|   | [LimitingMarkingsEmptyMessage](P_Spotfire_Dxp_Application_Visuals_VisualizationData_LimitingMarkingsEmptyMessage.md) | Gets or sets the message to show when the limiting markings are empty. This message is used when LimitingMarkingsEmptyBehavior is set to ShowMessage. |
|   | [LimitingMarkingsEmptyMessageFont](P_Spotfire_Dxp_Application_Visuals_VisualizationData_LimitingMarkingsEmptyMessageFont.md) | Obsolete.Gets or sets the font to use when the limiting markings are empty. This font is used when LimitingMarkingsEmptyBehavior is set to ShowMessage. |
|   | [LimitingMarkingsEmptyMessageFontMetadata](P_Spotfire_Dxp_Application_Visuals_VisualizationData_LimitingMarkingsEmptyMessageFontMetadata.md) | Gets or sets the font to use when the limiting markings are empty. This font is used when LimitingMarkingsEmptyBehavior is set to ShowMessage. |
|   | [MarkingCombinationMethod](P_Spotfire_Dxp_Application_Visuals_VisualizationData_MarkingCombinationMethod.md) | Gets or sets a value indicating how the data marking selections shall be combined to limit the data show by the visualization. |
|   | [MarkingLegendItem](P_Spotfire_Dxp_Application_Visuals_VisualizationData_MarkingLegendItem.md) | Gets the legend item for the marking. |
|   | [MarkingReference](P_Spotfire_Dxp_Application_Visuals_VisualizationData_MarkingReference.md) | Gets or sets the marking selection used to mark markers in the visualization. |
|   | [Relations](P_Spotfire_Dxp_Application_Visuals_VisualizationData_Relations.md) | Gets the preferred ColumnRelations for the visualization. |
|   | [Subsets](P_Spotfire_Dxp_Application_Visuals_VisualizationData_Subsets.md) | Gets the collection of subsets displayed in the visualization. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [UseActiveFiltering](P_Spotfire_Dxp_Application_Visuals_VisualizationData_UseActiveFiltering.md) | Gets or sets a value indicating whether to use the filtering from the page's filter panel or not. |
|   | [WhereClauseExpression](P_Spotfire_Dxp_Application_Visuals_VisualizationData_WhereClauseExpression.md) | Gets or sets the where clause (a boolean expression) that limits the data shown by the visualization, or null. Setting the expression to the empty string will set it to null. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoConfigure](M_Spotfire_Dxp_Application_Visuals_VisualizationData_AutoConfigure.md) | Configures with reasonable default values given the current data. |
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