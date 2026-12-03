# PolygonLayer Class

| PolygonLayer Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
A layer which renders polygon features on a map chart.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsMapChartLayer](T_Spotfire_Dxp_Application_Visuals_MapChartLayer.md)[Spotfire.Dxp.Application.VisualsFeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md)Spotfire.Dxp.Application.VisualsPolygonLayerNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] [ObsoleteAttribute("Use Spotfire.Dxp.Application.Visuals.Maps.MapChartDataLayer and Spotfire.Dxp.Application.Visuals.Maps.FeatureLayerVisualization instead.")] public sealed class PolygonLayer : FeatureLayer
```

The PolygonLayer type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [BorderColor](P_Spotfire_Dxp_Application_Visuals_PolygonLayer_BorderColor.md) | Gets or sets the border color of the geometries in this layer. |
|   | [BorderWidth](P_Spotfire_Dxp_Application_Visuals_PolygonLayer_BorderWidth.md) | Gets or sets the border width of the geometries in this layer. |
|   | [Color](P_Spotfire_Dxp_Application_Visuals_FeatureLayer_Color.md) | Gets or sets the primary color for this layer.(Inherited from[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md).) |
|   | [ColorAxis](P_Spotfire_Dxp_Application_Visuals_FeatureLayer_ColorAxis.md) | Gets the color axis that this layer is colored by.(Inherited from[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md).) |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Details](P_Spotfire_Dxp_Application_Visuals_FeatureLayer_Details.md) | Gets the details.(Inherited from[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md).) |
|   | [FeatureTableReference](P_Spotfire_Dxp_Application_Visuals_FeatureLayer_FeatureTableReference.md) | Gets the data table that this layer references.(Inherited from[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LabelColumn](P_Spotfire_Dxp_Application_Visuals_FeatureLayer_LabelColumn.md) | Gets or sets the label column.(Inherited from[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md).) |
|   | [LabelFont](P_Spotfire_Dxp_Application_Visuals_FeatureLayer_LabelFont.md) | Obsolete.Gets or sets the font used for the labels.(Inherited from[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md).) |
|   | [LabelFontMetadata](P_Spotfire_Dxp_Application_Visuals_FeatureLayer_LabelFontMetadata.md) | Gets or sets the font used for the labels.(Inherited from[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md).) |
|   | [LabelVisibility](P_Spotfire_Dxp_Application_Visuals_FeatureLayer_LabelVisibility.md) | Gets or sets a value indicating label visibility.(Inherited from[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md).) |
|   | [Name](P_Spotfire_Dxp_Application_Visuals_FeatureLayer_Name.md) | Gets the name.(Inherited from[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [XExtent](P_Spotfire_Dxp_Application_Visuals_FeatureLayer_XExtent.md) | Gets the X extent.(Inherited from[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md).) |
|   | [YExtent](P_Spotfire_Dxp_Application_Visuals_FeatureLayer_YExtent.md) | Gets the Y extent.(Inherited from[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md).) |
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
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)