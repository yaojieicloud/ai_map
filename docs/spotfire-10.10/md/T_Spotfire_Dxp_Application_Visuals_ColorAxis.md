# ColorAxis Class

| ColorAxis Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Axis used to define coloring within a visualization.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.VisualsAxis](T_Spotfire_Dxp_Application_Visuals_Axis.md)Spotfire.Dxp.Application.VisualsColorAxisNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(8, 0)] public sealed class ColorAxis : Axis
```

The ColorAxis type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AxisMode](P_Spotfire_Dxp_Application_Visuals_Axis_AxisMode.md) | Gets or sets the axis mode.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Binding](P_Spotfire_Dxp_Application_Visuals_Axis_Binding.md) | Gets or sets the axis binding.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Categorical](P_Spotfire_Dxp_Application_Visuals_ColorAxis_Categorical.md) | Gets the categorical part of this axis. Can be null for axes that do not support categorical expressions. |
|   | [CategoryMode](P_Spotfire_Dxp_Application_Visuals_Axis_CategoryMode.md) | Gets or sets a value controlling how a categorical axis responds to filtering. This property only affects axes where the categories are laid out spatially.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Coloring](P_Spotfire_Dxp_Application_Visuals_ColorAxis_Coloring.md) | Gets a Coloring object that controls how values are mapped to colors. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Continuous](P_Spotfire_Dxp_Application_Visuals_ColorAxis_Continuous.md) | Gets the continuous part of this axis. Can be null for axes that do not support continuous expressions. |
|   | [DefaultColor](P_Spotfire_Dxp_Application_Visuals_ColorAxis_DefaultColor.md) | Gets or sets the default color. |
|   | [EvaluationMode](P_Spotfire_Dxp_Application_Visuals_Axis_EvaluationMode.md) | Gets or sets a value controlling whether the axis expression should be evaluated on all data or on filtered data.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Expression](P_Spotfire_Dxp_Application_Visuals_Axis_Expression.md) | Gets or sets the expression that defines how data is mapped to this axis.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LegendItem](P_Spotfire_Dxp_Application_Visuals_ColorAxis_LegendItem.md) | Gets the legend item. |
|   | [Name](P_Spotfire_Dxp_Application_Visuals_Axis_Name.md) | Gets the axis name.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [ShowAllCategories](P_Spotfire_Dxp_Application_Visuals_Axis_ShowAllCategories.md) | Obsolete.Gets or sets a value indicating whether to show all categories or not. This property only affects categorical axes where the categories are laid out spatially. If set to true, categories that are filtered out will still be visible.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [TitleFont](P_Spotfire_Dxp_Application_Visuals_Axis_TitleFont.md) | Gets or sets the title font for this axis.(Inherited from[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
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