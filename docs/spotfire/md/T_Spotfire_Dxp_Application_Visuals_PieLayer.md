# PieLayer Class

| PieLayer Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
A layer which renders pie charts on a map chart.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsMapChartLayer](T_Spotfire_Dxp_Application_Visuals_MapChartLayer.md)[Spotfire.Dxp.Application.VisualsSymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md)Spotfire.Dxp.Application.VisualsPieLayerNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] [ObsoleteAttribute("Use Spotfire.Dxp.Application.Visuals.Maps.MapChartDataLayer and Spotfire.Dxp.Application.Visuals.Maps.MarkerLayerVisualization instead.")] public sealed class PieLayer : SymbolLayer
```

The PieLayer type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColorAxis](P_Spotfire_Dxp_Application_Visuals_PieLayer_ColorAxis.md) | Gets the color axis. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Details](P_Spotfire_Dxp_Application_Visuals_PieLayer_Details.md) | Gets the details. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LabelColumn](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_LabelColumn.md) | Gets the label column.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [LabelFont](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_LabelFont.md) | Obsolete.Gets or sets the font used for the labels.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [LabelFontMetadata](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_LabelFontMetadata.md) | Gets or sets the font used for the labels.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [LabelImageSize](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_LabelImageSize.md) | Gets or sets the size of labels showing images.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [LabelRenderer](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_LabelRenderer.md) | Gets the label renderer settings.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [LabelVisibility](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_LabelVisibility.md) | Gets or sets a value indicating label visibility.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [MarkerByAxis](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_MarkerByAxis.md) | Gets the axis to group markers by.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [MarkerLabelLayout](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_MarkerLabelLayout.md) | Gets or sets the marker label layout.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [MarkerSize](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_MarkerSize.md) | Gets or sets the size of the markers.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [MaxNumberOfLabels](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_MaxNumberOfLabels.md) | Gets or sets a value indicating max number of drawn labels.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [Name](P_Spotfire_Dxp_Application_Visuals_PieLayer_Name.md) | Gets the name.(Overrides[MapChartLayerName](P_Spotfire_Dxp_Application_Visuals_MapChartLayer_Name.md).) |
|   | [PositioningMethod](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_PositioningMethod.md) | Gets or sets the positioning method.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [SectorSizeAxis](P_Spotfire_Dxp_Application_Visuals_PieLayer_SectorSizeAxis.md) | Gets the sector size axis. |
|   | [ShowEmptyLabels](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_ShowEmptyLabels.md) | Gets or sets a value indicating whether a label with empty content should be shown or not.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [SizeAxis](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_SizeAxis.md) | Gets the size axis.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [VisualAttributes](P_Spotfire_Dxp_Application_Visuals_PieLayer_VisualAttributes.md) | Gets the visual attributes, such as labels and how the pie sectors are drawn. |
|   | [XAxis](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_XAxis.md) | Gets the ScaleAxis for the x-axis.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
|   | [YAxis](P_Spotfire_Dxp_Application_Visuals_SymbolLayer_YAxis.md) | Gets the ScaleAxis for the y-axis.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [SetLabelRenderer](M_Spotfire_Dxp_Application_Visuals_SymbolLayer_SetLabelRenderer.md) | Sets the label renderer.(Inherited from[SymbolLayer](T_Spotfire_Dxp_Application_Visuals_SymbolLayer.md).) |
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
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)