# Scale Class

| Scale Class | Spotfire 15.1 API Reference |
| --- | --- |
A Scale.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md)Spotfire.Dxp.Application.VisualsScaleNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(45, 0)] public sealed class Scale : ScaleBase
```

The Scale type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AdaptiveTimeLabels](P_Spotfire_Dxp_Application_Visuals_ScaleBase_AdaptiveTimeLabels.md) | Gets the AdaptiveTimeLabels settings associated with this instance.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Dock](P_Spotfire_Dxp_Application_Visuals_Scale_Dock.md) | Controls where the scale is displayed. |
|   | [FarSpan](P_Spotfire_Dxp_Application_Visuals_Scale_FarSpan.md) | Controls the size of the right/top scale area, when using multiple scales by color or dual scales. If setting -1, then a default span is used. |
|   | [Font](P_Spotfire_Dxp_Application_Visuals_ScaleBase_Font.md) | Obsolete.Gets or sets the font.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [FontMetadata](P_Spotfire_Dxp_Application_Visuals_ScaleBase_FontMetadata.md) | Gets or sets the font.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [Formatting](P_Spotfire_Dxp_Application_Visuals_ScaleBase_Formatting.md) | Gets the formatting for this scale.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [IndexedDock](P_Spotfire_Dxp_Application_Visuals_Scale_IndexedDock.md) | Controls where an individual scale is displayed. |
|   | [IndexedLabelOrientation](P_Spotfire_Dxp_Application_Visuals_ScaleBase_IndexedLabelOrientation.md) | Controls the label orientation.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [IndexedMaximumNumberOfTicks](P_Spotfire_Dxp_Application_Visuals_ScaleBase_IndexedMaximumNumberOfTicks.md) | Controls maximum number of ticks for dual scales. Use a ScaleDock value to specify which scale to access.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [IndexedScaleLabelLayout](P_Spotfire_Dxp_Application_Visuals_Scale_IndexedScaleLabelLayout.md) | Controls the method used for generating ticks and labels. |
|   | [IndexedShowAdditionalLogScaleGridlines](P_Spotfire_Dxp_Application_Visuals_ScaleBase_IndexedShowAdditionalLogScaleGridlines.md) | Controls whether to render additional minor log gridlines or not.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [IndexedShowGridlines](P_Spotfire_Dxp_Application_Visuals_ScaleBase_IndexedShowGridlines.md) | Controls whether to render gridlines or not.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [IndexedShowLabels](P_Spotfire_Dxp_Application_Visuals_ScaleBase_IndexedShowLabels.md) | Controls whether this ScaleBase renders the labels.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LabelLayout](P_Spotfire_Dxp_Application_Visuals_Scale_LabelLayout.md) | Gets or sets the method used for generating ticks and labels. |
|   | [LabelOrientation](P_Spotfire_Dxp_Application_Visuals_ScaleBase_LabelOrientation.md) | Gets or sets the label orientation.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [MaximumNumberOfTicks](P_Spotfire_Dxp_Application_Visuals_ScaleBase_MaximumNumberOfTicks.md) | Gets or sets the maximum number of ticks.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [NearSpan](P_Spotfire_Dxp_Application_Visuals_Scale_NearSpan.md) | Controls the size of the left/bottom scale area, when using multiple scales by color or dual scales. If setting -1, then a default span is used. |
|   | [ShowAdditionalLogScaleGridlines](P_Spotfire_Dxp_Application_Visuals_ScaleBase_ShowAdditionalLogScaleGridlines.md) | Gets or sets a value indicating whether to render additional gridlines for log scales.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [ShowGridlines](P_Spotfire_Dxp_Application_Visuals_ScaleBase_ShowGridlines.md) | Gets or sets a value indicating whether to render gridlines or not.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [ShowLabels](P_Spotfire_Dxp_Application_Visuals_ScaleBase_ShowLabels.md) | Gets or sets a value indicating whether this ScaleBase renders the labels.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
|   | [Span](P_Spotfire_Dxp_Application_Visuals_Scale_Span.md) | Gets or sets the span of the area. If setting -1, then a default span is used.(Overrides[ScaleBaseSpan](P_Spotfire_Dxp_Application_Visuals_ScaleBase_Span.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Visible](P_Spotfire_Dxp_Application_Visuals_ScaleBase_Visible.md) | Gets or sets a value indicating whether this ScaleBase is visible.(Inherited from[ScaleBase](T_Spotfire_Dxp_Application_Visuals_ScaleBase.md).) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)