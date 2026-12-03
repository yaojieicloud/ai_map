# CrossTablePlot Class

| CrossTablePlot Class | Spotfire 15.1 API Reference |
| --- | --- |
Cross table plot class.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsVisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.VisualsVisualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals.TablesTableBase](T_Spotfire_Dxp_Application_Visuals_Tables_TableBase.md)Spotfire.Dxp.Application.VisualsCrossTablePlotNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(36, 0)] [ToolContextAttribute] public sealed class CrossTablePlot : TableBase
```

The CrossTablePlot type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CellHeight](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_CellHeight.md) | Gets or sets the cell height. |
|   | [CellWidth](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_CellWidth.md) | Gets or sets the cell width. |
|   | [ColorCategory](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ColorCategory.md) | Gets or sets the category defining how color schemes can be applied. The category should be the name of one of the levels in either the row hierarchy or the column hierarchy. CategoryKey.Empty represents Column Names, presented as "(Cell Values)". |
|   | [Colorings](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_Colorings.md) | Gets the ColoringCollection for this plot. The ColoringCollection contains Coloring objects, and has methods to apply them to parts of the plot. |
|   | [ColumnAxis](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ColumnAxis.md) | Gets the column axis. |
|   | [ColumnHeaderHeights](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ColumnHeaderHeights.md) | Gets the height of the column headers. This is the headers on the top of the cross table. |
|   | [ColumnLabels](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ColumnLabels.md) | Gets the column axis labels object. |
|   | [ColumnSubtotals](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ColumnSubtotals.md) | Gets the column subtotals collection. |
|   | [ColumnSubtotalsLayout](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ColumnSubtotalsLayout.md) | Gets or sets a value indicating whether column subtotals should be displayed above or below the values. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Data](P_Spotfire_Dxp_Application_Visuals_Visualization_Data.md) | Gets the plot data.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [Description](P_Spotfire_Dxp_Application_Visuals_Visualization_Description.md) | Gets or sets the plot description.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [EmptyCellText](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_EmptyCellText.md) | Gets or sets the text to display when there is no data. |
|   | [ExportDataEnabled](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ExportDataEnabled.md) | Gets or sets a value indicating whether cross table data can be exported in the Web Player. |
|   | [Formatting](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_Formatting.md) | Gets the formatting for this cross table plot. |
|   | [HorizontalLegend](P_Spotfire_Dxp_Application_Visuals_Visualization_HorizontalLegend.md) | Gets the horizontal legend object for this plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [IndicateHiddenColumns](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_IndicateHiddenColumns.md) | Gets or sets a value indicating whether to show an extra empty column for hidden columns when using top N columns. |
|   | [IndicateHiddenRows](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_IndicateHiddenRows.md) | Gets or sets a value indicating whether to show an extra empty row for hidden rows when using top N rows. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Legend](P_Spotfire_Dxp_Application_Visuals_Visualization_Legend.md) | Gets the legend object for this plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [MeasureAxis](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_MeasureAxis.md) | Gets the measure axis. |
|   | [RowAxis](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_RowAxis.md) | Gets the row axis. |
|   | [RowHeaderScroll](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_RowHeaderScroll.md) | Gets or sets the row header horizontal scroll behavior. |
|   | [RowHeaderWidths](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_RowHeaderWidths.md) | Gets the width of the row headers. This is the headers to the left of the cross table. |
|   | [RowLabels](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_RowLabels.md) | Gets the row axis labels object. |
|   | [ShowAxisSelectors](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ShowAxisSelectors.md) | Gets or sets a value indicating whether to show axis selectors. |
|   | [ShowColumnGrandTotal](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ShowColumnGrandTotal.md) | Gets or sets a value indicating whether to show column grand total. |
|   | [ShowColumnSubtotals](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ShowColumnSubtotals.md) | Obsolete.Gets or sets a value indicating whether to show column subtotals for all levels. |
|   | [ShowContinuousColor](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ShowContinuousColor.md) | Gets or sets a value indicating whether to use continuous coloring for numeric cells. |
|   | [ShowDescription](P_Spotfire_Dxp_Application_Visuals_Visualization_ShowDescription.md) | Gets or sets a flag indicating whether to show the description or not.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [ShowGridlines](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ShowGridlines.md) | Gets or sets a value indicating whether to show gridlines. |
|   | [ShowRowGrandTotal](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ShowRowGrandTotal.md) | Gets or sets a value indicating whether to show row grand total. |
|   | [ShowTopNColumns](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ShowTopNColumns.md) | Gets or sets a value indicating whether top N columns should be activated. |
|   | [ShowTopNRows](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ShowTopNRows.md) | Gets or sets a value indicating whether top N rows should be activated. |
|   | [SortColumnsCategory](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_SortColumnsCategory.md) | Gets or sets a category key for sorting the columns. |
|   | [SortColumnsOrder](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_SortColumnsOrder.md) | Gets or sets the direction of sort when sorting columns. |
|   | [SortRowsCategory](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_SortRowsCategory.md) | Gets or sets a category key for sorting the rows. |
|   | [SortRowsMode](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_SortRowsMode.md) | Gets or sets the sort mode used when sorting rows. |
|   | [SortRowsOrder](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_SortRowsOrder.md) | Gets or sets the direction of sort when sorting rows. |
|   | [SupportsTransparency](P_Spotfire_Dxp_Application_Visuals_Visualization_SupportsTransparency.md) | Gets a value indicating whether transparency is supported.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
|   | [TableFont](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_TableFont.md) | Obsolete.Gets or sets the table font. |
|   | [TableFontMetadata](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_TableFontMetadata.md) | Gets or sets the table font. |
|   | [TableHeaderFont](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_TableHeaderFont.md) | Obsolete.Gets or sets the table header font. |
|   | [TableHeaderFontMetadata](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_TableHeaderFontMetadata.md) | Gets or sets the table header font. |
|   | [TableTotalsFont](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_TableTotalsFont.md) | Obsolete.Gets or sets the font for subtotals and grand total in the table. |
|   | [TableTotalsFontMetadata](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_TableTotalsFontMetadata.md) | Gets or sets the font for subtotals and grand total in the table. |
|   | [Title](P_Spotfire_Dxp_Application_Visuals_VisualContent_Title.md) | Gets or sets the Visual's title.(Inherited from[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).) |
|   | [TopNColumnCount](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_TopNColumnCount.md) | Gets or sets top N column count. |
|   | [TopNRowCount](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_TopNRowCount.md) | Gets or sets the top N row count. |
|   | [Totals](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_Totals.md) | Gets the totals definition. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transparency](P_Spotfire_Dxp_Application_Visuals_Visualization_Transparency.md) | Gets or sets the transparency for the plot.(Inherited from[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md).) |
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
|   | [CreateLayout](M_Spotfire_Dxp_Application_Visuals_CrossTablePlot_CreateLayout.md) | Creates a layout object that can be used to access the values in the table. |
|   | [ExportText](M_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ExportText.md) | Exports the content of the cross table as tab separated text. |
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
## Remarks

---
The cross table visualizes one or more measures specified by the expression on its[MeasureAxis](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_MeasureAxis.md).

            The[RowAxis](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_RowAxis.md)and[ColumnAxis](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_ColumnAxis.md)control how to split the data into rows and columns.
The cells in the table can be colored via the Colorings property, that can be used to specify coloring rules and how they should be applied.

In versions prior to 3.1, coloring is controlled via properties found under the MeasureAxis.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)