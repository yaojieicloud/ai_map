# RangeColorRule Class

| RangeColorRule Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
RangeColorRule represents a[ColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorRule.md)that is used to color all values within a range.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoringColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorRule.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionalColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionalColorRule.md)Spotfire.Dxp.Application.Visuals.ConditionalColoringRangeColorRuleNamespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(9, 0)] public sealed class RangeColorRule : ConditionalColorRule
```

The RangeColorRule type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Color](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionalColorRule_Color.md) | Gets or sets the color for this rule.(Inherited from[ConditionalColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionalColorRule.md).) |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [EndValue](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RangeColorRule_EndValue.md) | Gets or sets the end value for this rule. |
|   | [EndValueManualDisplayName](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RangeColorRule_EndValueManualDisplayName.md) | Gets or sets the user set displayname for the ending value. If set to null, the end value will be represented with an auto-generated name. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ManualDisplayName](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorRule_ManualDisplayName.md) | Gets or sets the display name. If set to null, the ColorRule will be represented with an auto-generated name.(Inherited from[ColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorRule.md).) |
|   | [StartValue](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RangeColorRule_StartValue.md) | Gets or sets the start value for this rule. |
|   | [StartValueManualDisplayName](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RangeColorRule_StartValueManualDisplayName.md) | Gets or sets the user set displayname for the starting value. If set to null, the start value will be represented with an auto-generated name. |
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
[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)