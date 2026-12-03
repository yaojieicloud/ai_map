# Scale3D Class

| Scale3D Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A Scale used by 3D Scatter Plot.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md)Spotfire.Dxp.Application.VisualsScale3DNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(4, 0)] public sealed class Scale3D : ScaleBase
```

The Scale3D type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Font](P_Spotfire_Dxp_Application_Visuals_ScaleBase_Font.md) | Gets or sets the font.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [Formatting](P_Spotfire_Dxp_Application_Visuals_ScaleBase_Formatting.md) | Gets the formatting for this scale.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [IndexedLabelOrientation](P_Spotfire_Dxp_Application_Visuals_ScaleBase_IndexedLabelOrientation.md) | Controls the label orientation.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [IndexedMaximumNumberOfTicks](P_Spotfire_Dxp_Application_Visuals_ScaleBase_IndexedMaximumNumberOfTicks.md) | Controls maximum number of ticks for dual scales. Use a ScaleDock value to specify which scale to access.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [IndexedShowGridlines](P_Spotfire_Dxp_Application_Visuals_ScaleBase_IndexedShowGridlines.md) | Controls whether to render gridlines or not.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [IndexedShowLabels](P_Spotfire_Dxp_Application_Visuals_ScaleBase_IndexedShowLabels.md) | Controls whether this ScaleBase renders the labels.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LabelOrientation](P_Spotfire_Dxp_Application_Visuals_ScaleBase_LabelOrientation.md) | Gets or sets the label orientation.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [MaximumNumberOfTicks](P_Spotfire_Dxp_Application_Visuals_ScaleBase_MaximumNumberOfTicks.md) | Gets or sets the maximum number of ticks.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [ShowGridlines](P_Spotfire_Dxp_Application_Visuals_ScaleBase_ShowGridlines.md) | Gets or sets a value indicating whether to render gridlines or not.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [ShowLabels](P_Spotfire_Dxp_Application_Visuals_ScaleBase_ShowLabels.md) | Gets or sets a value indicating whether this ScaleBase renders the labels.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [Span](P_Spotfire_Dxp_Application_Visuals_ScaleBase_Span.md) | Gets or sets the span of the area.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Visible](P_Spotfire_Dxp_Application_Visuals_ScaleBase_Visible.md) | Gets or sets a value indicating whether this ScaleBase is visible.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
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
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)