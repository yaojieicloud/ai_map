# PieChartVisualAttributes Class

| PieChartVisualAttributes Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Visual attributes used when rendering pie charts.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.VisualsPieChartVisualAttributesNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(17, 0)] public sealed class PieChartVisualAttributes : DocumentNode
```

The PieChartVisualAttributes type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LabelCategory](P_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes_LabelCategory.md) | Gets or sets a value indicating if the label contains the category. |
|   | [LabelFont](P_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes_LabelFont.md) | Gets or sets the font used for the labels. |
|   | [LabelPercentage](P_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes_LabelPercentage.md) | Gets or sets a value indicating if the label contains the percentage. |
|   | [LabelPercentageDecimalDigits](P_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes_LabelPercentageDecimalDigits.md) | Gets or sets the number of decimal digits for percentages. |
|   | [LabelPercentageLimit](P_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes_LabelPercentageLimit.md) | Gets or sets a value indicating the limit for label percentage. Labels with a percentage above this value will be rendered. |
|   | [LabelPosition](P_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes_LabelPosition.md) | Gets or sets a value indicating label position. |
|   | [LabelValue](P_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes_LabelValue.md) | Gets or sets a value indicating if the label contains the value. |
|   | [LabelVisibility](P_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes_LabelVisibility.md) | Gets or sets a value indicating label visibility. |
|   | [MaxNumberOfLabels](P_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes_MaxNumberOfLabels.md) | Gets or sets a value indicating max number of drawn labels. |
|   | [SortSectorsBySize](P_Spotfire_Dxp_Application_Visuals_PieChartVisualAttributes_SortSectorsBySize.md) | Gets or sets a value indicating if sectors are drawn sorted by size. |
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