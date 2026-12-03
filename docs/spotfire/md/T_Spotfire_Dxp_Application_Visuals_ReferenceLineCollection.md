# ReferenceLineCollection Class

| ReferenceLineCollection Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
A collection of[ReferenceLine](T_Spotfire_Dxp_Application_Visuals_ReferenceLine.md)objects.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModelDocumentNodeListBase](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md)[ReferenceLine](T_Spotfire_Dxp_Application_Visuals_ReferenceLine.md)Spotfire.Dxp.Application.VisualsReferenceLineCollectionNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ObsoleteAttribute("Use FittingModels instead.")] [PersistenceVersionAttribute(3, 0)] public sealed class ReferenceLineCollection : DocumentNodeListBase<ReferenceLine>
```

The ReferenceLineCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Count.md) | Gets the number of elements contained in this instance.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Item](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Item.md) | Gets the element at the specified index.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddNew](M_Spotfire_Dxp_Application_Visuals_ReferenceLineCollection_AddNew.md) | Obsolete.Adds a reference line based on a given expression. |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_ReferenceLineCollection_Clear.md) | Obsolete.Removes all items from this collection. |
|   | [Contains](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Contains.md) | Determines whether the specified value is in this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_GetEnumerator.md) | Returns an enumerator that iterates through this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_IndexOf.md) | Searches for the specified value and returns the zero-based index of the first occurrence within this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [Move](M_Spotfire_Dxp_Application_Visuals_ReferenceLineCollection_Move.md) | Obsolete.Moves the item at the specified index to a new location in the collection. |
|   | [Remove](M_Spotfire_Dxp_Application_Visuals_ReferenceLineCollection_Remove.md) | Obsolete.Removes the first occurrence of the given item from this collection. |
|   | [RemoveAt](M_Spotfire_Dxp_Application_Visuals_ReferenceLineCollection_RemoveAt.md) | Obsolete.Removes the item at the specified index. |
|   | [ToArray](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_ToArray.md) | Copies the elements of the collection to a new array.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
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
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)