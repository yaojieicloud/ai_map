# VirtualValueRendererSettings Class

| VirtualValueRendererSettings Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
VirtualValueRenderer is a composite renderer, that uses a virtual column producer to get data and then render it using another renderer.[VirtualValueRenderer](F_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererTypeIdentifiers_VirtualValueRenderer.md)can be used

            for labels in map chart and scatter plot, and in[ExpressionDetailItem](T_Spotfire_Dxp_Application_Visuals_ExpressionDetailItem.md). VirtualValueRenderer can not be used in table plot.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.Visuals.ValueRenderersValueRendererSettings](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererSettings.md)Spotfire.Dxp.Application.Visuals.ValueRenderersVirtualValueRendererSettingsNamespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(8, 0)] public sealed class VirtualValueRendererSettings : ValueRendererSettings
```

The VirtualValueRendererSettings type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererSettings_TypeId.md) | Gets the type identifier of the renderer.(Inherited from[ValueRendererSettings](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererSettings.md).) |
|   | [ValueRenderer](P_Spotfire_Dxp_Application_Visuals_ValueRenderers_VirtualValueRendererSettings_ValueRenderer.md) | Gets the renderer settings. |
|   | [VirtualColumnProducer](P_Spotfire_Dxp_Application_Visuals_ValueRenderers_VirtualValueRendererSettings_VirtualColumnProducer.md) | Gets the VirtualColumnProducer. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [SetValueRenderer](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_VirtualValueRendererSettings_SetValueRenderer.md) | Sets the label renderer. |
|   | [SetVirtualColumnProducer](M_Spotfire_Dxp_Application_Visuals_ValueRenderers_VirtualValueRendererSettings_SetVirtualColumnProducer.md) | Sets the virtual column producer. |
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
[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)[ScatterPlotSetLabelRenderer(TypeIdentifier)](M_Spotfire_Dxp_Application_Visuals_ScatterPlot_SetLabelRenderer.md)[SymbolLayerSetLabelRenderer(TypeIdentifier)](M_Spotfire_Dxp_Application_Visuals_SymbolLayer_SetLabelRenderer.md)[ExpressionDetailItemSetValueRenderer(TypeIdentifier)](M_Spotfire_Dxp_Application_Visuals_ExpressionDetailItem_SetValueRenderer.md)