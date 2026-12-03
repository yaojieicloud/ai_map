# MapChart Class

| MapChart Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a map chart visualization.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsVisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.VisualsVisualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.VisualsTrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md)Spotfire.Dxp.Application.Visuals.MapsMapChartNamespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ToolContextAttribute] [PersistenceVersionAttribute(71, 0)] public sealed class MapChart : TrellisVisualization
```

The MapChart type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoZoom](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_AutoZoom.md) | Gets or sets a value indicating whether to auto-zoom. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Data](P_Spotfire_Dxp_Application_Visuals_Visualization_Data.md) | Gets the plot data.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [DefaultFont](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_DefaultFont.md) | Obsolete.Gets or sets the default font for the plot.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [DefaultFontMetadata](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_DefaultFontMetadata.md) | Gets or sets the default font for the plot.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [Description](P_Spotfire_Dxp_Application_Visuals_Visualization_Description.md) | Gets or sets the plot description.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [HorizontalLegend](P_Spotfire_Dxp_Application_Visuals_Visualization_HorizontalLegend.md) | Gets the horizontal legend object for this plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [InteractionMode](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_InteractionMode.md) | Gets or sets a the interaction mode. |
|   | [InteractiveLayerReference](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_InteractiveLayerReference.md) | Gets or sets the interactive layer, that is, the data layer that will respond to user interaction like mark and highlight. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LayerHandlerState](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_LayerHandlerState.md) | Gets or sets the layer handler widget state. |
|   | [Layers](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_Layers.md) | Gets the map layers in the order back to front. |
|   | [Legend](P_Spotfire_Dxp_Application_Visuals_Visualization_Legend.md) | Gets the legend object for this plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [MarkingMode](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_MarkingMode.md) | Gets or sets a the marking mode. |
|   | [Projection](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_Projection.md) | Gets or sets the display projection for the map chart, or None if this map chart is showing non-geographical data. |
|   | [ScaleFont](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_ScaleFont.md) | Obsolete.Gets or sets the font used for the scale. |
|   | [ScaleFontMetadata](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_ScaleFontMetadata.md) | Gets or sets the font metadata used for the scale. |
|   | [ShowDescription](P_Spotfire_Dxp_Application_Visuals_Visualization_ShowDescription.md) | Gets or sets a flag indicating whether to show the description or not.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [ShowInteractionMode](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_ShowInteractionMode.md) | Gets or sets a value indicating whether to show interaction mode control. |
|   | [ShowLayerHandler](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_ShowLayerHandler.md) | Gets or sets a value indicating whether to show the layer handler. |
|   | [ShowNavigationControls](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_ShowNavigationControls.md) | Gets or sets a value indicating whether to show the navigation controls. |
|   | [ShowScale](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_ShowScale.md) | Gets or sets a value indicating whether to show the scale. |
|   | [ShowSearchField](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_ShowSearchField.md) | Gets or sets a value indicating whether to show the search field. |
|   | [SupportsTransparency](P_Spotfire_Dxp_Application_Visuals_Visualization_SupportsTransparency.md) | Gets a value indicating whether transparency is supported.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Title](P_Spotfire_Dxp_Application_Visuals_VisualContent_Title.md) | Gets or sets the Visual's title.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transform](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_Transform.md) | Gets or sets the transform for this map chart. This is used when the x and y in the data need to be displayed with scaling. |
|   | [Transparency](P_Spotfire_Dxp_Application_Visuals_Visualization_Transparency.md) | Gets or sets the transparency for the plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Trellis](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_Trellis.md) | Gets the trellis.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [TrellisLayerReference](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_TrellisLayerReference.md) | Gets or sets the trellis layer, that is, the data layer that will control trellising. |
|   | [TypeId](P_Spotfire_Dxp_Application_Visuals_VisualContent_TypeId.md) | Gets the type identifier for the visual.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [UseSeparateColorForMarkedItems](P_Spotfire_Dxp_Application_Visuals_Visualization_UseSeparateColorForMarkedItems.md) | Gets or sets a value indicating whether to use a separate color for marked items.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [ViewExtent](P_Spotfire_Dxp_Application_Visuals_Maps_MapChart_ViewExtent.md) | Gets or sets the view extent. |
|   | [Visual](P_Spotfire_Dxp_Application_Visuals_VisualContent_Visual.md) | Gets the visual instance, or null if this instance is not owned by a visual.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ApplyUserPreferences](M_Spotfire_Dxp_Application_Visuals_VisualContent_ApplyUserPreferences.md) | Applies user preferences to a newly created visual.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [AutoConfigure](M_Spotfire_Dxp_Application_Visuals_VisualContent_AutoConfigure.md) | Configures a newly created visual with reasonable default values given the current data set.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [AutoConfigureLayers](M_Spotfire_Dxp_Application_Visuals_Maps_MapChart_AutoConfigureLayers.md) | Loads the default layers for a Map Chart (e.g. base Map Layer, TMS Layer or Feature Layer) and causes the main thread to hang until these default layers are loaded. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetRenderTrigger](M_Spotfire_Dxp_Application_Visuals_VisualContent_GetRenderTrigger.md) | Gets a trigger signaling that the visualization has changed and needs to be re-rendered. Note that it does not trigger when highlight changes.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsConfigurationValid](M_Spotfire_Dxp_Application_Visuals_Visualization_IsConfigurationValid.md) | Determines whether the current plot configuration is valid.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [RefreshOnDemandData](M_Spotfire_Dxp_Application_Visuals_Visualization_RefreshOnDemandData.md) | Refreshes data in data tables that depends on other data and is not automatically updated. This includes on-demand data with manual refresh, data functions with update behavior Manual and calculations with update behavior Invalidate. Only data tables used by this visualization will be included.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Render](M_Spotfire_Dxp_Application_Visuals_VisualContent_Render.md) | Obsolete.Renders the visual to the specified graphics context.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [ResetViewExtent](M_Spotfire_Dxp_Application_Visuals_Maps_MapChart_ResetViewExtent.md) | Sets the view extent to the union of all layers that have the property IncludeInResetViewExtent set to true. |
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
[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)