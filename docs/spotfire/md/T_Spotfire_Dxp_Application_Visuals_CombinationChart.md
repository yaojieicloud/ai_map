# CombinationChart Class

| CombinationChart Class | Spotfire 15.1 API Reference |
| --- | --- |
The CombinationChart class can render series of data as bars or lines.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsVisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.VisualsVisualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.VisualsTrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md)Spotfire.Dxp.Application.VisualsCombinationChartNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ToolContextAttribute] [PersistenceVersionAttribute(72, 0)] public sealed class CombinationChart : TrellisVisualization
```

The CombinationChart type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Bars](P_Spotfire_Dxp_Application_Visuals_CombinationChart_Bars.md) | Gets the properties for bar series. |
|   | [ColorAxis](P_Spotfire_Dxp_Application_Visuals_CombinationChart_ColorAxis.md) | Gets the axis that controls how data is split into series with assigned colors. |
|   | [CompensateForMissingTimeSeriesValues](P_Spotfire_Dxp_Application_Visuals_CombinationChart_CompensateForMissingTimeSeriesValues.md) | Gets or sets a value indicating whether the visualization should inject empty values for missing time series data. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Data](P_Spotfire_Dxp_Application_Visuals_Visualization_Data.md) | Gets the plot data.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [DefaultFont](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_DefaultFont.md) | Obsolete.Gets or sets the default font for the plot.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [DefaultFontMetadata](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_DefaultFontMetadata.md) | Gets or sets the default font for the plot.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [Description](P_Spotfire_Dxp_Application_Visuals_Visualization_Description.md) | Gets or sets the plot description.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Details](P_Spotfire_Dxp_Application_Visuals_CombinationChart_Details.md) | Gets the details displayed in tooltips. |
|   | [FittingModels](P_Spotfire_Dxp_Application_Visuals_CombinationChart_FittingModels.md) | Gets the fitting models. |
|   | [HorizontalLegend](P_Spotfire_Dxp_Application_Visuals_Visualization_HorizontalLegend.md) | Gets the horizontal legend object for this plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [IndexedSeriesType](P_Spotfire_Dxp_Application_Visuals_CombinationChart_IndexedSeriesType.md) | Gets an object that can be used to control the series type of each series. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LabelFont](P_Spotfire_Dxp_Application_Visuals_CombinationChart_LabelFont.md) | Obsolete.Gets or sets the font used for the labels. |
|   | [LabelFontMetadata](P_Spotfire_Dxp_Application_Visuals_CombinationChart_LabelFontMetadata.md) | Gets or sets the font used for the labels. |
|   | [LabelVisibility](P_Spotfire_Dxp_Application_Visuals_CombinationChart_LabelVisibility.md) | Gets or sets a value indicating label visibility. |
|   | [Layers](P_Spotfire_Dxp_Application_Visuals_CombinationChart_Layers.md) | Gets the collection of layers. |
|   | [Legend](P_Spotfire_Dxp_Application_Visuals_Visualization_Legend.md) | Gets the legend object for this plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Lines](P_Spotfire_Dxp_Application_Visuals_CombinationChart_Lines.md) | Gets the properties for line series. |
|   | [MaxNumberOfLabels](P_Spotfire_Dxp_Application_Visuals_CombinationChart_MaxNumberOfLabels.md) | Gets or sets a value indicating max number of drawn labels. Allowed values are 0 to 200. |
|   | [Orientation](P_Spotfire_Dxp_Application_Visuals_CombinationChart_Orientation.md) | Gets or sets the orientation of the bars. |
|   | [SeriesLegendItem](P_Spotfire_Dxp_Application_Visuals_CombinationChart_SeriesLegendItem.md) | Gets the legend item that displays series information. |
|   | [SeriesType](P_Spotfire_Dxp_Application_Visuals_CombinationChart_SeriesType.md) | Gets or sets the default series type. Use the to modify the series type for each series. |
|   | [ShowDescription](P_Spotfire_Dxp_Application_Visuals_Visualization_ShowDescription.md) | Gets or sets a flag indicating whether to show the description or not.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [SortBy](P_Spotfire_Dxp_Application_Visuals_CombinationChart_SortBy.md) | Gets or sets a CategoryKey that identifies the series to sort the X axis by. |
|   | [SupportsTransparency](P_Spotfire_Dxp_Application_Visuals_Visualization_SupportsTransparency.md) | Gets a value indicating whether transparency is supported.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Title](P_Spotfire_Dxp_Application_Visuals_VisualContent_Title.md) | Gets or sets the Visual's title.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transparency](P_Spotfire_Dxp_Application_Visuals_Visualization_Transparency.md) | Gets or sets the transparency for the plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Trellis](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_Trellis.md) | Gets the trellis.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Visuals_VisualContent_TypeId.md) | Gets the type identifier for the visual.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [UseSeparateColorForMarkedItems](P_Spotfire_Dxp_Application_Visuals_Visualization_UseSeparateColorForMarkedItems.md) | Gets or sets a value indicating whether to use a separate color for marked items.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Visual](P_Spotfire_Dxp_Application_Visuals_VisualContent_Visual.md) | Gets the visual instance, or null if this instance is not owned by a visual.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [XAxis](P_Spotfire_Dxp_Application_Visuals_CombinationChart_XAxis.md) | Gets the X axis. |
|   | [YAxis](P_Spotfire_Dxp_Application_Visuals_CombinationChart_YAxis.md) | Gets the Y axis. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ApplyUserPreferences](M_Spotfire_Dxp_Application_Visuals_VisualContent_ApplyUserPreferences.md) | Applies user preferences to a newly created visual.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [AutoConfigure](M_Spotfire_Dxp_Application_Visuals_VisualContent_AutoConfigure.md) | Configures a newly created visual with reasonable default values given the current data set.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetRenderTrigger](M_Spotfire_Dxp_Application_Visuals_VisualContent_GetRenderTrigger.md) | Gets a trigger signaling that the visualization has changed and needs to be re-rendered. Note that it does not trigger when highlight changes.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsConfigurationValid](M_Spotfire_Dxp_Application_Visuals_Visualization_IsConfigurationValid.md) | Determines whether the current plot configuration is valid.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [RefreshOnDemandData](M_Spotfire_Dxp_Application_Visuals_Visualization_RefreshOnDemandData.md) | Refreshes data in data tables that depends on other data and is not automatically updated. This includes on-demand data with manual refresh, data functions with update behavior Manual and calculations with update behavior Invalidate. Only data tables used by this visualization will be included.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Render](M_Spotfire_Dxp_Application_Visuals_VisualContent_Render.md) | Obsolete.Renders the visual to the specified graphics context.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetFilterRules](M_Spotfire_Dxp_Application_Visuals_Visualization_TryGetFilterRules.md) | Try to get the filter rules for the plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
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