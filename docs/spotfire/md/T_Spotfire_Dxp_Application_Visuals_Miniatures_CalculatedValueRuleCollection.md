# CalculatedValueRuleCollection Class

| CalculatedValueRuleCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the set of rules in a[CalculatedValueMiniatureVisualization](T_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueMiniatureVisualization.md)that are used to determine 

            the color and fontstyle of the rendered value.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.Visuals.MiniaturesCalculatedValueRuleCollectionNamespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(9, 0)] public sealed class CalculatedValueRuleCollection : DocumentNode, IEnumerable<CalculatedValueRule>, IEnumerable
```

The CalculatedValueRuleCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_Count.md) | Gets the count. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Item](P_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_Item.md) | Gets the CalculatedValueRule at the specified index. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddBottomNRule(Int32, Color, FontStyleFlags)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddBottomNRule_2.md) | Adds a bottom N rule to the end of the collection. |
|   | [AddBottomNRule(Int32, Color, FontStyle)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddBottomNRule_3.md) | Obsolete.Adds a bottom N rule to the end of the collection. |
|   | [AddBottomNRule(ConditionValue, Color, FontStyleFlags)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddBottomNRule.md) | Adds a bottom N rule to the end of the collection. |
|   | [AddBottomNRule(ConditionValue, Color, FontStyle)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddBottomNRule_1.md) | Obsolete.Adds a bottom N rule to the end of the collection. |
|   | [AddExpressionRule(String, Color, FontStyleFlags)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddExpressionRule.md) | Adds a new expression rule to the end of the collection. |
|   | [AddExpressionRule(String, Color, FontStyle)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddExpressionRule_1.md) | Obsolete.Adds a new expression rule to the end of the collection. |
|   | [AddRangeRule(ConditionValue, ConditionValue, Color, FontStyleFlags)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddRangeRule.md) | Adds a range rule to the end of the collection. |
|   | [AddRangeRule(ConditionValue, ConditionValue, Color, FontStyle)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddRangeRule_1.md) | Obsolete.Adds a range rule to the end of the collection. |
|   | [AddStringRule(StringComparisonOperator, ConditionValue, Color, FontStyleFlags)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddStringRule.md) | Adds a string color rule to the end of the collection. |
|   | [AddStringRule(StringComparisonOperator, ConditionValue, Color, FontStyle)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddStringRule_1.md) | Obsolete.Adds a string color rule to the end of the collection. |
|   | [AddThresholdRule(RuleComparisonOperator, ConditionValue, Color, FontStyleFlags)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddThresholdRule.md) | Adds a threshold color rule to the end of the collection. |
|   | [AddThresholdRule(RuleComparisonOperator, ConditionValue, Color, FontStyle)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddThresholdRule_1.md) | Obsolete.Adds a threshold color rule to the end of the collection. |
|   | [AddTopNRule(Int32, Color, FontStyleFlags)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddTopNRule_2.md) | Adds a top N rule to the end of the collection. |
|   | [AddTopNRule(Int32, Color, FontStyle)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddTopNRule_3.md) | Obsolete.Adds a top N rule to the end of the collection. |
|   | [AddTopNRule(ConditionValue, Color, FontStyleFlags)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddTopNRule.md) | Adds a top N rule to the end of the collection. |
|   | [AddTopNRule(ConditionValue, Color, FontStyle)](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_AddTopNRule_1.md) | Obsolete.Adds a top N rule to the end of the collection. |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_Clear.md) | Clears this collection, removing all rules. |
|   | [Contains](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_Contains.md) | Determines whether the collection contains a specified rule. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetEnumerator](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_GetEnumerator.md) | Returns an enumerator that iterates through the CalculatedValueRules in this Coloring. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_IndexOf.md) | Determines the index of a specific rule in the collection. |
|   | [Move](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_Move.md) | Moves a rule at the specified index to another location in the collection. |
|   | [Remove](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_Remove.md) | Removes the specified rule from the collection. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through this collection. |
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
[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)