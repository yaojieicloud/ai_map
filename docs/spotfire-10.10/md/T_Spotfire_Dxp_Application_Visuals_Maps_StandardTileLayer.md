# StandardTileLayer Class

| StandardTileLayer Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tiled map layer using the standard web map service.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.Visuals.MapsMapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md)[Spotfire.Dxp.Application.Visuals.MapsTileLayer](T_Spotfire_Dxp_Application_Visuals_Maps_TileLayer.md)Spotfire.Dxp.Application.Visuals.MapsStandardTileLayerNamespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(17, 0)] public sealed class StandardTileLayer : TileLayer
```

The StandardTileLayer type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Enabled](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_Enabled.md) | Gets or sets a value indicating whether this MapChartLayer is enabled.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
|   | [Extent](P_Spotfire_Dxp_Application_Visuals_Maps_StandardTileLayer_Extent.md) | Gets the extent.(Overrides[MapChartLayerExtent](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_Extent.md).) |
|   | [IncludeInAutoZoom](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_IncludeInAutoZoom.md) | Gets or sets a value indicating whether this layer's extent should be taken into account when auto-zooming.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
|   | [IncludeInResetViewExtent](P_Spotfire_Dxp_Application_Visuals_Maps_TileLayer_IncludeInResetViewExtent.md) | Gets or sets a value indicating whether this layer's extent should be taken into account when resetting view extent.(Inherited from[TileLayer](T_Spotfire_Dxp_Application_Visuals_Maps_TileLayer.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Projection](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_Projection.md) | Gets or sets the projection for this layer, or None if using non-geographical data.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
|   | [ServiceName](P_Spotfire_Dxp_Application_Visuals_Maps_StandardTileLayer_ServiceName.md) | Gets or sets the name of the map service to use, for example "Basic map" or "Roads". If the service is not found, the map layer is still valid except there will be a visualization issue and no map tiles will be displayed. |
|   | [SupportsTransparency](P_Spotfire_Dxp_Application_Visuals_Maps_TileLayer_SupportsTransparency.md) | Gets a value indicating whether the layer supports transparency or not.(Inherited from[TileLayer](T_Spotfire_Dxp_Application_Visuals_Maps_TileLayer.md).) |
|   | [Title](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_Title.md) | Gets or sets the title for this layer.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transparency](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_Transparency.md) | Gets or sets the transparency.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
|   | [VisibleZoomLevelRange](P_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer_VisibleZoomLevelRange.md) | Gets or sets the zoom level range where this MapChartLayer is visible. Use Unlimited for unlimited zoom level range.(Inherited from[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AvailableServiceNames](M_Spotfire_Dxp_Application_Visuals_Maps_StandardTileLayer_AvailableServiceNames.md) | Retrieves a list of available service names from the map server. Note that this operation can be slow. |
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
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)