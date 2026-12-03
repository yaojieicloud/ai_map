# WmsLayer Class

| WmsLayer Class | Spotfire 15.1 API Reference |
| --- | --- |
Web map service (WMS) layer.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.Visuals.MapsMapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md)Spotfire.Dxp.Application.Visuals.MapsWmsLayerNamespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(70, 0)] public sealed class WmsLayer : MapChartLayer
```

The WmsLayer type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CacheImages](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_CacheImages.md) | Gets or sets a value indicating whether images should be cached in the browser cache. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CopyrightInfoItems](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_CopyrightInfoItems.md) | Gets the list of copyright information items for this layer. This list is undoable and can be modified directly. |
|   | [Enabled](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_Enabled.md) | Gets or sets a value indicating whether this MapChartLayer is enabled.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
|   | [Extent](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_Extent.md) | Gets the extent.(Overrides[MapChartLayerExtent](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_Extent.md).) |
|   | [IncludeInAutoZoom](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_IncludeInAutoZoom.md) | Gets or sets a value indicating whether this layer's extent should be taken into account when auto-zooming.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
|   | [IncludeInResetViewExtent](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_IncludeInResetViewExtent.md) | Gets or sets a value indicating whether this layer's extent should be taken into account when resetting view extent.(Overrides[MapChartLayerIncludeInResetViewExtent](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_IncludeInResetViewExtent.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Legend](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_Legend.md) | Gets the legend object for this layer. |
|   | [LegendStyleImagesItem](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_LegendStyleImagesItem.md) | Gets the legend item for this layer visualization. |
|   | [LegendTitleItem](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_LegendTitleItem.md) | Gets the legend title item for this layer visualization. |
|   | [Projection](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_Projection.md) | Gets or sets the projection for this layer, or None if using non-geographical data.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
|   | [ServiceBaseUri](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_ServiceBaseUri.md) | Gets or sets the base URI of the WMS. |
|   | [ShowWarnings](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_ShowWarnings.md) | Gets or sets a value indicating whether warnings for projection mismatch and missing tiles should be shown. |
|   | [StoreCredentials](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_StoreCredentials.md) | Gets or sets a value indicating whether credentials for the layer are stored in the dxp file |
|   | [Sublayers](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_Sublayers.md) | Gets the sublayers. |
|   | [SupportsTransparency](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_SupportsTransparency.md) | Gets a value indicating whether the layer supports transparency or not.(Overrides[MapChartLayerSupportsTransparency](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_SupportsTransparency.md).) |
|   | [TiledRendering](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_TiledRendering.md) | Gets or sets a value indicating whether a tiled schema should be used when rendering. |
|   | [Title](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_Title.md) | Gets or sets the title for this layer.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transparency](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_Transparency.md) | Gets or sets the transparency.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
|   | [UseCredentials](P_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_UseCredentials.md) | Gets or sets a value indicating whether credentials are used for WMS layer. When false it might be because the authentication method currently used is OAuth. |
|   | [VisibleZoomLevelRange](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_VisibleZoomLevelRange.md) | Gets or sets the zoom level range where this MapChartLayer is visible. Use Unlimited for unlimited zoom level range.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoConfigure](M_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_AutoConfigure.md) | Auto-configures the map chart layer.(Overrides[MapChartLayerAutoConfigure](M_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_AutoConfigure.md).) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [SetServicePassword](M_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_SetServicePassword.md) | Sets the password for a WMS layer. The password is stored in clear text in the document. |
|   | [SetServiceUserName](M_Spotfire_Dxp_Application_Visuals_Maps_WmsLayer_SetServiceUserName.md) | Sets the username for a WMS layer. The username is stored in clear text in the document. |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)