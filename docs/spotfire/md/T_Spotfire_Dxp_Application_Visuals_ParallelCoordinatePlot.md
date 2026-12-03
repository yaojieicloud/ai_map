# ParallelCoordinatePlot Class

| ParallelCoordinatePlot Class | Spotfire 15.1 API Reference |
| --- | --- |
Representation of a Parallel Coordinate Plot.

            A PCP displays data using lines, where each record (in the unaggregated case)

            is represented by a profile, or line, through the graph.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsVisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.VisualsVisualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.VisualsTrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md)Spotfire.Dxp.Application.VisualsParallelCoordinatePlotNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ToolContextAttribute] [PersistenceVersionAttribute(17, 0)] public sealed class ParallelCoordinatePlot : TrellisVisualization
```

The ParallelCoordinatePlot type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [BottomScale](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_BottomScale.md) | Gets the bottom scale (the plot's columns). |
|   | [BreakOnEmpty](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_BreakOnEmpty.md) | Gets or sets a value indicating whether the lines break on empty values. |
|   | [ColorAxis](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_ColorAxis.md) | Gets the color axis. |
|   | [Columns](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_Columns.md) | Gets the columns for the plot. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Data](P_Spotfire_Dxp_Application_Visuals_Visualization_Data.md) | Gets the plot data.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [DefaultFont](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_DefaultFont.md) | Obsolete.Gets or sets the default font for the plot.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [DefaultFontMetadata](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_DefaultFontMetadata.md) | Gets or sets the default font for the plot.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [Description](P_Spotfire_Dxp_Application_Visuals_Visualization_Description.md) | Gets or sets the plot description.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Details](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_Details.md) | Gets the details displayed in tooltips. |
|   | [HorizontalLegend](P_Spotfire_Dxp_Application_Visuals_Visualization_HorizontalLegend.md) | Gets the horizontal legend object for this plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LabelFont](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_LabelFont.md) | Obsolete.Gets or sets the font used for the labels. |
|   | [LabelFontMetadata](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_LabelFontMetadata.md) | Gets or sets the font used for the labels. |
|   | [LabelVisibility](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_LabelVisibility.md) | Gets or sets a value indicating label visibility. |
|   | [LeftScale](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_LeftScale.md) | Gets the left scale (the percentage axis). |
|   | [Legend](P_Spotfire_Dxp_Application_Visuals_Visualization_Legend.md) | Gets the legend object for this plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [LineByAxis](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_LineByAxis.md) | Gets the line by axis. |
|   | [LineWidth](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_LineWidth.md) | Gets or sets the width of the lines. Allowed values are 1-10. |
|   | [MaxNumberOfLabels](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_MaxNumberOfLabels.md) | Gets or sets the maximum number of drawn labels. |
|   | [RightScale](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_RightScale.md) | Gets the right scale (the selected column's scale). |
|   | [ShowDescription](P_Spotfire_Dxp_Application_Visuals_Visualization_ShowDescription.md) | Gets or sets a flag indicating whether to show the description or not.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [ShowLineLabels](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_ShowLineLabels.md) | Gets or sets a value indicating whether to show line labels. |
|   | [ShowMarkerLabels](P_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlot_ShowMarkerLabels.md) | Gets or sets a value indicating whether to show marker labels. |
|   | [SupportsTransparency](P_Spotfire_Dxp_Application_Visuals_Visualization_SupportsTransparency.md) | Gets a value indicating whether transparency is supported.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Title](P_Spotfire_Dxp_Application_Visuals_VisualContent_Title.md) | Gets or sets the Visual's title.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transparency](P_Spotfire_Dxp_Application_Visuals_Visualization_Transparency.md) | Gets or sets the transparency for the plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Trellis](P_Spotfire_Dxp_Application_Visuals_TrellisVisualization_Trellis.md) | Gets the trellis.(Inherited from[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Visuals_VisualContent_TypeId.md) | Gets the type identifier for the visual.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [UseSeparateColorForMarkedItems](P_Spotfire_Dxp_Application_Visuals_Visualization_UseSeparateColorForMarkedItems.md) | Gets or sets a value indicating whether to use a separate color for marked items.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Visual](P_Spotfire_Dxp_Application_Visuals_VisualContent_Visual.md) | Gets the visual instance, or null if this instance is not owned by a visual.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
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