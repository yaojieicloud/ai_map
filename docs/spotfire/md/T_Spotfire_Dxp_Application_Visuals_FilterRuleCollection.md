# FilterRuleCollection Class

| FilterRuleCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a list of rules in a[Visualization](T_Spotfire_Dxp_Application_Visuals_Visualization.md)that are used to filter visualization items.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.VisualsFilterRuleCollectionNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(12, 0)] public sealed class FilterRuleCollection : DocumentNode, IEnumerable, IEnumerable<FilterRule>
```

The FilterRuleCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_Count.md) | Gets the count. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Item](P_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_Item.md) | Gets the FilterRule at the specified index. Includes all filter rules even disabled filter rules. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddBottomNRule(String, ConditionValue, Boolean)](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_AddBottomNRule.md) | Adds a bottom N rule to the end of the collection. |
|   | [AddBottomNRule(String, Int32, Boolean)](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_AddBottomNRule_1.md) | Adds a bottom N rule to the end of the collection. |
|   | [AddExpressionRule](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_AddExpressionRule.md) | Adds a new expression rule to the end of the collection. |
|   | [AddRangeRule](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_AddRangeRule.md) | Adds a range rule to the end of the collection. |
|   | [AddStringRule](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_AddStringRule.md) | Adds a string rule to the end of the collection. |
|   | [AddThresholdRule](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_AddThresholdRule.md) | Adds a threshold rule to the end of the collection. |
|   | [AddTopNRule(String, ConditionValue, Boolean)](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_AddTopNRule.md) | Adds a top N rule to the end of the collection. |
|   | [AddTopNRule(String, Int32, Boolean)](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_AddTopNRule_1.md) | Adds a top N rule to the end of the collection. |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_Clear.md) | Clears this collection, removing all filter rules. |
|   | [Contains](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_Contains.md) | Determines whether the collection contains a specified rule. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetEnumerator](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_IndexOf.md) | Determines the index of a specific rule in the collection. |
|   | [Move](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_Move.md) | Moves a rule at the specified index to another location in the collection. |
|   | [Remove](M_Spotfire_Dxp_Application_Visuals_FilterRuleCollection_Remove.md) | Removes the specified rule from the collection. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | IEnumerableFilterRuleGetEnumerator | Gets an enumerator that iterates through this FilterRuleCollection. |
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