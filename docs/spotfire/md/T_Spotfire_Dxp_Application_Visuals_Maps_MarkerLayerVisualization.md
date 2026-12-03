# MarkerLayerVisualization Class

| MarkerLayerVisualization Class | Spotfire 15.1 API Reference |
| --- | --- |
The visualization for map chart marker layers (see[MapChartDataLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartDataLayer.md)).
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsVisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.VisualsVisualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.VisualsTrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md)[Spotfire.Dxp.Application.Visuals.MapsLayerVisualization](T_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization.md)Spotfire.Dxp.Application.Visuals.MapsMarkerLayerVisualizationNamespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(14, 0)] public sealed class MarkerLayerVisualization : LayerVisualization
```

The MarkerLayerVisualization type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ActiveGeocodingTableReference](P_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization_ActiveGeocodingTableReference.md) | Gets the active data table used for the current geocoding configuration. May return null.(Inherited from[LayerVisualization](T_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization.md).) |
|   | [AdjustMarkerSizeToZoomLevel](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_AdjustMarkerSizeToZoomLevel.md) | Gets or sets a value indicating whether marker size should be adjusted to current zoom level. |
|   | [ColorAxis](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_ColorAxis.md) | Gets the color axis. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Data](P_Spotfire_Dxp_Application_Visuals_Visualization_Data.md) | Gets the plot data.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [DefaultFont](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_DefaultFont.md) | Obsolete.Gets or sets the default font for the plot.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [DefaultFontMetadata](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_DefaultFontMetadata.md) | Gets or sets the default font for the plot.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [Description](P_Spotfire_Dxp_Application_Visuals_Visualization_Description.md) | Gets or sets the plot description.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Details](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_Details.md) | Gets the details. |
|   | [DrawingOrderAxis](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_DrawingOrderAxis.md) | Gets the drawing order axis. |
|   | [GeocodingTableReferences](P_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization_GeocodingTableReferences.md) | Gets the data tables to be used when geocoding.(Inherited from[LayerVisualization](T_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization.md).) |
|   | [HorizontalLegend](P_Spotfire_Dxp_Application_Visuals_Visualization_HorizontalLegend.md) | Gets the horizontal legend object for this plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LabelColumn](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_LabelColumn.md) | Gets the label column. |
|   | [LabelFont](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_LabelFont.md) | Obsolete.Gets or sets the font used for the labels. |
|   | [LabelFontMetadata](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_LabelFontMetadata.md) | Gets or sets the font metadata used for the labels. |
|   | [LabelImageSize](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_LabelImageSize.md) | Gets or sets the size of labels showing images. |
|   | [LabelLayout](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_LabelLayout.md) | Gets or sets the label layout. |
|   | [LabelRenderer](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_LabelRenderer.md) | Gets the label renderer settings. |
|   | [LabelVisibility](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_LabelVisibility.md) | Gets or sets a value indicating label visibility. |
|   | [Legend](P_Spotfire_Dxp_Application_Visuals_Visualization_Legend.md) | Gets the legend object for this plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [LegendItem](P_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization_LegendItem.md) | Gets the legend item for this layer visualization.(Inherited from[LayerVisualization](T_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization.md).) |
|   | [LineConnection](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_LineConnection.md) | Gets the line connection. |
|   | [MarkerByAxis](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_MarkerByAxis.md) | Gets the axis to group markers by. |
|   | [MarkerClass](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_MarkerClass.md) | Gets or sets the class type of the markers in this marker layer visualization. Using this property the markers can be switched between simple markers, tiled markers and separate charts (for example pies). |
|   | [MarkerSize](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_MarkerSize.md) | Gets or sets the size of the markers. |
|   | [MaxNumberOfLabels](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_MaxNumberOfLabels.md) | Gets or sets a value indicating max number of drawn labels. |
|   | [PieMarker](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_PieMarker.md) | Gets the pie marker settings to use when this plot is configured to show pies. |
|   | [PositioningMethod](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_PositioningMethod.md) | Gets or sets the positioning method. |
|   | [RotationAxis](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_RotationAxis.md) | Gets the marker rotation axis. |
|   | [ShapeAxis](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_ShapeAxis.md) | Gets the axis that can be used to alter the expression by which marker shapes are chosen. |
|   | [ShowDescription](P_Spotfire_Dxp_Application_Visuals_Visualization_ShowDescription.md) | Gets or sets a flag indicating whether to show the description or not.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [ShowEmptyLabels](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_ShowEmptyLabels.md) | Gets or sets a value indicating whether a label with empty content should be shown or not. |
|   | [SizeAxis](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_SizeAxis.md) | Gets the size axis. |
|   | [SupportsTransparency](P_Spotfire_Dxp_Application_Visuals_Visualization_SupportsTransparency.md) | Gets a value indicating whether transparency is supported.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Title](P_Spotfire_Dxp_Application_Visuals_VisualContent_Title.md) | Gets or sets the Visual's title.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transparency](P_Spotfire_Dxp_Application_Visuals_Visualization_Transparency.md) | Gets or sets the transparency for the plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Trellis](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_Trellis.md) | Gets the trellis.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [TrellisingFollowsMainLayer](P_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization_TrellisingFollowsMainLayer.md) | Gets or sets a value indicating whether this visualization should be trellised the same way as the main trellis layer in the map chart, see TrellisLayerReference. The default value is false.(Inherited from[LayerVisualization](T_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Visuals_VisualContent_TypeId.md) | Gets the type identifier for the visual.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [UseSeparateColorForMarkedItems](P_Spotfire_Dxp_Application_Visuals_Visualization_UseSeparateColorForMarkedItems.md) | Gets or sets a value indicating whether to use a separate color for marked items.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Visual](P_Spotfire_Dxp_Application_Visuals_VisualContent_Visual.md) | Gets the visual instance, or null if this instance is not owned by a visual.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [XAxis](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_XAxis.md) | Gets the ScaleAxis for the x-axis. |
|   | [XJitter](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_XJitter.md) | Gets or sets the amount of jittering in the x-direction. |
|   | [YAxis](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_YAxis.md) | Gets the ScaleAxis for the y-axis. |
|   | [YJitter](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_YJitter.md) | Gets or sets the amount of jittering in the y-direction. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ApplyUserPreferences](M_Spotfire_Dxp_Application_Visuals_VisualContent_ApplyUserPreferences.md) | Applies user preferences to a newly created visual.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [AutoConfigure](M_Spotfire_Dxp_Application_Visuals_VisualContent_AutoConfigure.md) | Configures a newly created visual with reasonable default values given the current data set.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [AutoConfigureGeocoding](M_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization_AutoConfigureGeocoding.md) | Automatically configures geocoding for this layer by (optionally) attempting to apply column classification, (optionally) changing the geocoding axis expression, and then applying automatic geocoding hierarchies.(Inherited from[LayerVisualization](T_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization.md).) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetRenderTrigger](M_Spotfire_Dxp_Application_Visuals_VisualContent_GetRenderTrigger.md) | Gets a trigger signaling that the visualization has changed and needs to be re-rendered. Note that it does not trigger when highlight changes.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsConfigurationValid](M_Spotfire_Dxp_Application_Visuals_Visualization_IsConfigurationValid.md) | Determines whether the current plot configuration is valid.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [RefreshOnDemandData](M_Spotfire_Dxp_Application_Visuals_Visualization_RefreshOnDemandData.md) | Refreshes data in data tables that depends on other data and is not automatically updated. This includes on-demand data with manual refresh, data functions with update behavior Manual and calculations with update behavior Invalidate. Only data tables used by this visualization will be included.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Render](M_Spotfire_Dxp_Application_Visuals_VisualContent_Render.md) | Obsolete.Renders the visual to the specified graphics context.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [SetLabelRenderer](M_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_SetLabelRenderer.md) | Sets the label renderer. |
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