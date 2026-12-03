# ReferenceLayerData Class

| ReferenceLayerData Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the data for a layer of reference elements.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.Visuals.ReferenceElementsReferenceLayerDataNamespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(72, 0)] public sealed class ReferenceLayerData : DocumentNode
```

The ReferenceLayerData type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ApplyParentDataLimiting](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_ApplyParentDataLimiting.md) | Gets or sets a value indicating whether the layer shall use the data limitation of the parent visualization. If true, all limiting markings and filterings of the parent are applied as limiting for the layer, in addition to any other limiting specified by the layers itself. The limiting where clause of the parent, if any, is applied if the layer uses the same data table as the parent. |
|   | [ColumnNameMatchTarget](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_ColumnNameMatchTarget.md) | Gets or sets a value that override the standard column name matching behavior to instead match on columns from this target axis. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataTableReference](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_DataTableReference.md) | Gets or sets the DataTable that this reference layer uses, or null if it inherits the data table from the parent visualization. |
|   | [EvaluationModes](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_EvaluationModes.md) | Gets or sets the evaluation modes, describing which axes to group by. The grouping expressions used on the X, Color and Trellis axes are defined by the corresponding axis in the parent visualization. However, in a ReferenceLayer the X and Color expressions can be overridden and additional grouping can be performed. See EvaluationModes. |
|   | [Filterings](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_Filterings.md) | Gets the collection of auxiliary selections to filter the reference layer data by. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LimitByMarking](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_LimitByMarking.md) | Gets or sets a value indicating whether to limit the reference layer to the marked data. |
|   | [LimitingMarkingsEmptyBehavior](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_LimitingMarkingsEmptyBehavior.md) | Gets or sets the behavior for when the limiting markings are empty. |
|   | [MarkingCombinationMethod](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_MarkingCombinationMethod.md) | Gets or sets a value indicating how the data marking selections shall be combined to limit the data shown by the reference layer. |
|   | [Relations](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_Relations.md) | Gets the visualizationRelations. |
|   | [ShowMultipleTablesMismatchWarnings](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_ShowMultipleTablesMismatchWarnings.md) | Gets or sets a value indicating whether to show mismatch warnings |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [UseActiveFiltering](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_UseActiveFiltering.md) | Gets or sets a value indicating whether to use the filtering from the page's filter panel or not. |
|   | [ValueAxis](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_ValueAxis.md) | Gets or sets a value indicating which axis in the parent visualization that is the value axis. |
|   | [WhereClauseExpression](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData_WhereClauseExpression.md) | Gets or sets the where clause expression that limits the data shown by the reference layer. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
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
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ReferenceElements Namespace](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)