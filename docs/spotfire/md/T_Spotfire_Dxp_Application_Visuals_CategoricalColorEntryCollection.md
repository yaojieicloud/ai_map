# CategoricalColorEntryCollection Class

| CategoricalColorEntryCollection Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
A keyed collection that maps between[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)and[CategoricalColorEntry](T_Spotfire_Dxp_Application_Visuals_CategoricalColorEntry.md).
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModelDocumentNodeKeyedCollectionBase](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2.md)[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md),[CategoricalColorEntry](T_Spotfire_Dxp_Application_Visuals_CategoricalColorEntry.md)Spotfire.Dxp.Application.VisualsCategoricalColorEntryCollectionNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] [ObsoleteAttribute("Use Coloring instead.")] public sealed class CategoricalColorEntryCollection : DocumentNodeKeyedCollectionBase<CategoryKey, CategoricalColorEntry>, IDeserializationCallback
```

The CategoricalColorEntryCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2_Count.md) | Gets the count.(Inherited from[DocumentNodeKeyedCollectionBaseTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Item](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2_Item.md) | Gets the TNode at the specified index.(Inherited from[DocumentNodeKeyedCollectionBaseTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Contains](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2_Contains.md) | Determines whether this DocumentNodeKeyedCollectionBaseTKey, TNode contains the specified node.(Inherited from[DocumentNodeKeyedCollectionBaseTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2.md).) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2_GetEnumerator.md) | Returns an enumerator that iterates through the collection.(Inherited from[DocumentNodeKeyedCollectionBaseTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2_IndexOf.md) | Gets the index of the specified node, or -1 if the node is not contained in this instance.(Inherited from[DocumentNodeKeyedCollectionBaseTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2.md).) |
|   | [ToArray](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2_ToArray.md) | Copies the nodes of this DocumentNodeKeyedCollectionBaseTKey, TNode to a new array.(Inherited from[DocumentNodeKeyedCollectionBaseTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through this collection.(Inherited from[DocumentNodeKeyedCollectionBaseTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2.md).) |
|   | [IDeserializationCallbackOnDeserialization](M_Spotfire_Dxp_Application_Visuals_CategoricalColorEntryCollection_System_Runtime_Serialization_IDeserializationCallback_OnDeserialization.md) | Runs when the entire object graph has been deserialized. |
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