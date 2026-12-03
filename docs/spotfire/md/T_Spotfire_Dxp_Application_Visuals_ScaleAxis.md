# ScaleAxis Class

| ScaleAxis Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents an X or Y axis in a visualization. It is used to map values 

            to an axis, typically by applying a range. When mapping, the scale axis 

            can transform the values.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsAxis](T_Spotfire_Dxp_Application_Visuals_Axis.md)[Spotfire.Dxp.Application.VisualsScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md)Spotfire.Dxp.Application.VisualsScaleAxisNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(45, 0)] public sealed class ScaleAxis : ScaleAxisBase
```

The ScaleAxis type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AxisMode](P_Spotfire_Dxp_Application_Visuals_Axis_AxisMode.md) | Gets the axis mode.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Binding](P_Spotfire_Dxp_Application_Visuals_Axis_Binding.md) | Gets or sets the axis binding.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Categorical](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_Categorical.md) | Gets the categorical axis.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [CategoryMode](P_Spotfire_Dxp_Application_Visuals_Axis_CategoryMode.md) | Gets or sets a value controlling how a categorical axis responds to filtering. This property only affects axes where the categories are laid out spatially.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Continuous](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_Continuous.md) | Gets the continuous axis.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [ErrorBars](P_Spotfire_Dxp_Application_Visuals_ScaleAxis_ErrorBars.md) | Gets the error bars. |
|   | [EvaluationMode](P_Spotfire_Dxp_Application_Visuals_Axis_EvaluationMode.md) | Gets or sets a value controlling whether the axis expression should be evaluated on all data or on filtered data.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Expression](P_Spotfire_Dxp_Application_Visuals_Axis_Expression.md) | Gets or sets the expression that defines how data is mapped to this axis.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [IncludeZeroInAutoZoom](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IncludeZeroInAutoZoom.md) | Controls if zero should be included on numeric range when auto zooming.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [IndexedIncludeZeroInAutoZoom](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IndexedIncludeZeroInAutoZoom.md) | Controls the IncludeZeroInAutoZoom for individual scales.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [IndexedRange](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IndexedRange.md) | Controls the Range for individual scales.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [IndexedReversed](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IndexedReversed.md) | Reverses the axis for individual scales. The returned indexedBool can be used to set and get reverse for individual scales.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [IndexedTransformType](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IndexedTransformType.md) | Represents the axis transformation type for individual scales. The returned indexedTransformType can be used to set and get the axisTransformType for individual scales.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [IndividualScaling](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IndividualScaling.md) | Enables individual scaling.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [IndividualScalingMode](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IndividualScalingMode.md) | Gets or sets the scaling mode that defines what the individual scaling is based on.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ManualZoom](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_ManualZoom.md) | Controls whether this axis automatically zooms to show the filtered data, or zooms manually using the ZoomRange.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [Name](P_Spotfire_Dxp_Application_Visuals_Axis_Name.md) | Gets the axis name.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Range](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_Range.md) | Gets or sets the overall range of this axis.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [Reversed](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_Reversed.md) | Gets or sets the value indicating whether the axis is reversed.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [Scale](P_Spotfire_Dxp_Application_Visuals_ScaleAxis_Scale.md) | Gets the scale properties. |
|   | [ScaleLabels](P_Spotfire_Dxp_Application_Visuals_ScaleAxis_ScaleLabels.md) | Gets the scale labels object. |
|   | [ShowAllCategories](P_Spotfire_Dxp_Application_Visuals_Axis_ShowAllCategories.md) | Obsolete.Gets or sets a value indicating whether to show all categories or not. This property only affects categorical axes where the categories are laid out spatially. If set to true, categories that are filtered out will still be visible.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [ShowAxisSelector](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_ShowAxisSelector.md) | Gets or sets a value indicating whether an axis selector should be shown for this axis.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [TitleFont](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_TitleFont.md) | Obsolete.Gets or sets the title font.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [TitleFontMetadata](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_TitleFontMetadata.md) | Gets or sets the title font.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TransformType](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_TransformType.md) | Represents the axis transformation type.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
|   | [ZoomRange](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_ZoomRange.md) | Get or sets the visible range of the axis.(Inherited from[ScaleAxisBase](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md).) |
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
## Remarks

---
The visualization type defines the axis characteristics.
The scale axis always has only one Scale, which is used to control how the scale is drawn in the user interface. It can nevertheless implement multiple scales for the Y axis in scatter plots and line charts. Multiple scales is a way to set different transforms and ranges for subsets of data in the data set.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)