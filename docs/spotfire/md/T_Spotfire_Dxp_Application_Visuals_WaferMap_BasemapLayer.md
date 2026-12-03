# BasemapLayer Class

| BasemapLayer Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a supporting basemap layer in the[WaferMap](T_Spotfire_Dxp_Application_Visuals_WaferMap_WaferMap.md). Used to show the

            wafer outline and other visual elements that can be derived from a wafer configuration.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.Visuals.LayersLayer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md)Spotfire.Dxp.Application.Visuals.WaferMapBasemapLayerNamespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(72, 0)] public sealed class BasemapLayer : Layer
```

The BasemapLayer type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ConfigurationId](P_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer_ConfigurationId.md) | Gets or sets the name of the wafer configuration to use for this layer. In order for this property to be used, the ConfigurationSourceType property must be set to Predefined. |
|   | [ConfigurationSourceType](P_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer_ConfigurationSourceType.md) | Gets or sets the wafer configuration source type. This can be either Predefined or Visualization. |
|   | [ConfigurationVisualizationReference](P_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer_ConfigurationVisualizationReference.md) | Gets or sets a layer to retrieve the configuration from. In order for this property to be used, the ConfigurationSourceType property must be set to Visualization. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Crosshair](P_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer_Crosshair.md) | Gets an object with the visual properties for the crosshair. |
|   | [DieGrid](P_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer_DieGrid.md) | Gets an object with the visual properties for the die grid. |
|   | [DisplayName](P_Spotfire_Dxp_Application_Visuals_Layers_Layer_DisplayName.md) | Gets the display name.(Inherited from[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md).) |
|   | [EdgeExclusionPercent](P_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer_EdgeExclusionPercent.md) | Gets or sets the percentage of the wafer radius excluded from the die grid. Expressed as a percent (2 means 2%). The default value is 2. The valid range is [-50, 100]; negative values extend the effective radius beyond the wafer outline. |
|   | [Enabled](P_Spotfire_Dxp_Application_Visuals_Layers_Layer_Enabled.md) | Gets or sets a value indicating whether this layer is enabled.(Inherited from[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md).) |
|   | [FieldGrid](P_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer_FieldGrid.md) | Gets an object with the visual properties for the exposure field grid. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Name](P_Spotfire_Dxp_Application_Visuals_Layers_Layer_Name.md) | Gets or sets the name of this Layer instance. If set to a non-empty string, this name is used as the DisplayName of this instance.(Inherited from[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md).) |
|   | [NotchScaleFactor](P_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer_NotchScaleFactor.md) | Gets or sets the notch scale factor which determines how much the notch should be scaled on screen. Typically, the notch is very small compared to the wafer and can be hard to see, so this scale factor can be used to make it more visible. The default value is 2, which exaggerates the size of the notch on screen. The valid range is [0, 10]. |
|   | [Outline](P_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer_Outline.md) | Gets an object with the visual properties for the wafer outline. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [MoveTo](M_Spotfire_Dxp_Application_Visuals_Layers_Layer_MoveTo.md) | Moves this instance to the specified targetCollection. This Layer is removed from the LayerCollection where is currently resides and placed last in the targetCollection.(Inherited from[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md).) |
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
Supported in: 15.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)