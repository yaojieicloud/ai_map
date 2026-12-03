# ReferenceLine Class

| ReferenceLine Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Represents a Reference Line on an axis of a plot.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.VisualsReferenceLineNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ObsoleteAttribute("Use FittingModels instead.")] [PersistenceVersionAttribute(3, 0)] public sealed class ReferenceLine : DocumentNode
```

The ReferenceLine type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AffectsAutoZoom](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_AffectsAutoZoom.md) | Obsolete.Gets or sets a value indicating whether this line affects the auto zoom functionality. |
|   | [AxisReference](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_AxisReference.md) | Obsolete.Gets the axis this line is defined for. |
|   | [Color](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_Color.md) | Obsolete.Gets or sets the color by which this line is rendered. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DisplayName](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_DisplayName.md) | Obsolete.Gets the display name for the line. |
|   | [Expression](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_Expression.md) | Obsolete.Gets or sets the expression used to calculate the value to draw at when line type is Expression. |
|   | [Formatter](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_Formatter.md) | Obsolete.Gets or sets the formatter used for this line. This is property is null by default, meaning the line will find a suitable formatter automatically. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsBackground](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_IsBackground.md) | Obsolete.Gets or sets a value controlling if this line is rendered behind other features in the plot. |
|   | [LabelDisplayMode](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_LabelDisplayMode.md) | Obsolete.Gets or sets a value indicating how the label should be drawn for this line. |
|   | [LineStyle](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_LineStyle.md) | Obsolete.Gets or sets the line style. |
|   | [ShowLabel](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_ShowLabel.md) | Obsolete.Gets or sets a value indicating if a label should be drawn for this line. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [UseAxisTransform](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_UseAxisTransform.md) | Obsolete.Gets or sets a value indicating whether or not to use the axis transform in calculations for the reference line. |
|   | [Width](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_Width.md) | Obsolete.Gets or sets the width of this line. |
|   | [Visible](P_Spotfire_Dxp_Application_Visuals_ReferenceLine_Visible.md) | Obsolete.Gets or sets a value indicating whether this line is visible. |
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
## Remarks

---
Objects of this class cannot be created using this class. Instead,

            the[AddNew(ScaleAxis, String)](M_Spotfire_Dxp_Application_Visuals_ReferenceLineCollection_AddNew.md)method of the[ReferenceLineCollection](T_Spotfire_Dxp_Application_Visuals_ReferenceLineCollection.md)of the plot must be used.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)