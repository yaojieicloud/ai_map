# ReferenceLayerColorAxis Class

| ReferenceLayerColorAxis Class | Spotfire 15.1 API Reference |
| --- | --- |
Color axis for reference layers.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsAxis](T_Spotfire_Dxp_Application_Visuals_Axis.md)[Spotfire.Dxp.Application.VisualsColorAxis](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md)Spotfire.Dxp.Application.Visuals.ReferenceElementsReferenceLayerColorAxisNamespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(71, 0)] public sealed class ReferenceLayerColorAxis : ColorAxis
```

The ReferenceLayerColorAxis type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AxisMode](P_Spotfire_Dxp_Application_Visuals_Axis_AxisMode.md) | Gets the axis mode.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Binding](P_Spotfire_Dxp_Application_Visuals_Axis_Binding.md) | Gets or sets the axis binding.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Categorical](P_Spotfire_Dxp_Application_Visuals_ColorAxis_Categorical.md) | Gets the categorical part of this axis. Can be null for axes that do not support categorical expressions.(Inherited from[ColorAxis](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md).) |
|   | [CategoryMode](P_Spotfire_Dxp_Application_Visuals_Axis_CategoryMode.md) | Gets or sets a value controlling how a categorical axis responds to filtering. This property only affects axes where the categories are laid out spatially.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Coloring](P_Spotfire_Dxp_Application_Visuals_ColorAxis_Coloring.md) | Gets a Coloring object that controls how values are mapped to colors.(Inherited from[ColorAxis](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md).) |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Continuous](P_Spotfire_Dxp_Application_Visuals_ColorAxis_Continuous.md) | Gets the continuous part of this axis. Can be null for axes that do not support continuous expressions.(Inherited from[ColorAxis](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md).) |
|   | [DefaultColor](P_Spotfire_Dxp_Application_Visuals_ColorAxis_DefaultColor.md) | Gets or sets the default color.(Inherited from[ColorAxis](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md).) |
|   | [EvaluationMode](P_Spotfire_Dxp_Application_Visuals_Axis_EvaluationMode.md) | Gets or sets a value controlling whether the axis expression should be evaluated on all data or on filtered data.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Expression](P_Spotfire_Dxp_Application_Visuals_Axis_Expression.md) | Gets or sets the expression that defines how data is mapped to this axis.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [InheritScale](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerColorAxis_InheritScale.md) | Gets or sets a value indicating whether this instance inherits the color scale from the color axis in the parent visualization. If se to false, this instance specifies a coloring to use for the associated ReferenceLayer that is independent of the coloring used in the parent visualization. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LegendItem](P_Spotfire_Dxp_Application_Visuals_ColorAxis_LegendItem.md) | Gets the legend item.(Inherited from[ColorAxis](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md).) |
|   | [Name](P_Spotfire_Dxp_Application_Visuals_Axis_Name.md) | Gets the axis name.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [ShowAllCategories](P_Spotfire_Dxp_Application_Visuals_Axis_ShowAllCategories.md) | Obsolete.Gets or sets a value indicating whether to show all categories or not. This property only affects categorical axes where the categories are laid out spatially. If set to true, categories that are filtered out will still be visible.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [TitleFont](P_Spotfire_Dxp_Application_Visuals_Axis_TitleFont.md) | Obsolete.Gets or sets the title font for this axis.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [TitleFontMetadata](P_Spotfire_Dxp_Application_Visuals_Axis_TitleFontMetadata.md) | Gets or sets the title font for this axis.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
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