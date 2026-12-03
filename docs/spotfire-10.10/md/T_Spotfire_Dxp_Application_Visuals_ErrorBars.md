# ErrorBars Class

| ErrorBars Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents Error Bars on a[ScaleAxis](T_Spotfire_Dxp_Application_Visuals_ScaleAxis.md).
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.VisualsErrorBarsNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(12, 0)] public sealed class ErrorBars : DocumentNode
```

The ErrorBars type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Enabled](P_Spotfire_Dxp_Application_Visuals_ErrorBars_Enabled.md) | Gets or sets whether or not the error bars are enabled. |
|   | [FixedColor](P_Spotfire_Dxp_Application_Visuals_ErrorBars_FixedColor.md) | Gets or sets the fixed color used for drawing error bars when UseMarkerColor is false. |
|   | [IncludeInAxisRange](P_Spotfire_Dxp_Application_Visuals_ErrorBars_IncludeInAxisRange.md) | Gets or sets whether or not the error bars should be included in the axis range of the visualization. |
|   | [IndexedEnabled](P_Spotfire_Dxp_Application_Visuals_ErrorBars_IndexedEnabled.md) | Gets the indexed enabled property. |
|   | [IndexedLowerExpression](P_Spotfire_Dxp_Application_Visuals_ErrorBars_IndexedLowerExpression.md) | Gets the indexed Lower Expression property. |
|   | [IndexedUpperExpression](P_Spotfire_Dxp_Application_Visuals_ErrorBars_IndexedUpperExpression.md) | Gets the indexed Upper Expression property. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LegendItemReference](P_Spotfire_Dxp_Application_Visuals_ErrorBars_LegendItemReference.md) | Gets a reference to the corresponding legend item. |
|   | [LowerExpression](P_Spotfire_Dxp_Application_Visuals_ErrorBars_LowerExpression.md) | Gets or sets the expression used to define the lower error of the error bar. |
|   | [ShowEndCaps](P_Spotfire_Dxp_Application_Visuals_ErrorBars_ShowEndCaps.md) | Gets or sets whether or not the error bars should be drawn using end caps. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [UpperExpression](P_Spotfire_Dxp_Application_Visuals_ErrorBars_UpperExpression.md) | Gets or sets the expression used to define the upper error of the error bar. |
|   | [UseMarkerColor](P_Spotfire_Dxp_Application_Visuals_ErrorBars_UseMarkerColor.md) | Gets or sets whether to use marker colors when drawing error bars. |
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
## Remarks

---
Error bars are lines drawn from the center of a marker (or from the end of a bar in a

             bar chart) to indicate the error (uncertainty) of a measurement or aggregation.
## Examples

---
The following example sets the Y axis expression in a line chart, and a corresponding

             error bar expression.
```csharp
lineChart.YAxis.Expression = "Avg([Sales]) as MySales, Avg([Profit]) as MyProfit"; CategoryKey salesKey = new CategoryKey("MySales"); lineChart.YAxis.ErrorBars.IndexedEnabled[salesKey] = true; lineChart.YAxis.ErrorBars.IndexedUpperExpression[salesKey] = "StdErr(Sales)"; lineChart.YAxis.ErrorBars.IndexedLowerExpression[salesKey] = "StdErr(Sales)"; CategoryKey profitKey = new CategoryKey("MyProfit"); lineChart.YAxis.ErrorBars.IndexedEnabled[profitKey] = true; lineChart.YAxis.ErrorBars.IndexedUpperExpression[profitKey] = "StdErr(Profit)"; lineChart.YAxis.ErrorBars.IndexedLowerExpression[profitKey] = "StdErr(Profit)";
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)