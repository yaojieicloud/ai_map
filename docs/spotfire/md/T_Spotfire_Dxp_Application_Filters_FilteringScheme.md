# FilteringScheme Class

| FilteringScheme Class | Spotfire 15.1 API Reference |
| --- | --- |
AFilteringSchemecontains[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)separated in[FilterCollection](T_Spotfire_Dxp_Application_Filters_FilterCollection.md)s

            for each[DataTable](T_Spotfire_Dxp_Data_DataTable.md)in the[Document](T_Spotfire_Dxp_Application_Document.md).
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModelDocumentNodeListBase](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md)[FilterCollection](T_Spotfire_Dxp_Application_Filters_FilterCollection.md)[Spotfire.Dxp.Framework.DocumentModelDocumentNodeList](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md)[FilterCollection](T_Spotfire_Dxp_Application_Filters_FilterCollection.md)Spotfire.Dxp.Application.FiltersFilteringSchemeNamespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class FilteringScheme : DocumentNodeList<FilterCollection>
```

The FilteringScheme type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoConfigureFilterCollections](P_Spotfire_Dxp_Application_Filters_FilteringScheme_AutoConfigureFilterCollections.md) | Gets or sets a value indicating whether to auto configure filter collections. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Count.md) | Gets the number of elements contained in this instance.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [DefaultFilterCollection](P_Spotfire_Dxp_Application_Filters_FilteringScheme_DefaultFilterCollection.md) | Gets the default filter collection. |
|   | [FilteringSelectionReference](P_Spotfire_Dxp_Application_Filters_FilteringScheme_FilteringSelectionReference.md) | Gets the filtering selection. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ItemInt32](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Item.md) | Gets or sets the element at the specified index.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [ItemDataTable](P_Spotfire_Dxp_Application_Filters_FilteringScheme_Item.md) | Gets the FilterCollection for the specified data table. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Add.md) | Adds an item to this collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [AddRange](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_AddRange.md) | Adds the elements of the specified collection to the end of this collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [AutoConfigure](M_Spotfire_Dxp_Application_Filters_FilteringScheme_AutoConfigure.md) | Sets the property AutoConfigureFilterCollections to true and invokes AutoConfigure on all existing FilterCollections. |
|   | [Clear](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Clear.md) | Removes all items from this collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [Contains](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Contains.md) | Determines whether the specified value is in this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_GetEnumerator.md) | Returns an enumerator that iterates through this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_IndexOf.md) | Searches for the specified value and returns the zero-based index of the first occurrence within this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [Insert](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Insert.md) | Inserts an element into this collection at the specified index.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [InsertRange](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_InsertRange.md) | Inserts the elements of the specified collection at the specified index in this collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [Move](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Move.md) | Moves the item at the specified index to a new location in the collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [Remove](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Remove.md) | Removes the first occurrence of a specific object from this collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [RemoveAt](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_RemoveAt.md) | Removes the element at the specified index.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [RemoveRange](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_RemoveRange.md) | Removes a range of count elements starting at the specified index.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [ReplaceAll](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_ReplaceAll.md) | Replaces the contents of the list with the elements in the specified collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [ResetAllFilters](M_Spotfire_Dxp_Application_Filters_FilteringScheme_ResetAllFilters.md) | Resets all filters in all FilterCollections of this FilteringScheme. |
|   | [ToArray](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_ToArray.md) | Copies the elements of the collection to a new array.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | ICollectionTContains | Determines whether the ICollectionT contains a specific value.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | ICollectionTCopyTo | Copies the elements of the ICollectionT to an Array, starting at a particular Array index.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | ICollectionTCount | Gets the number of elements contained in the ICollectionT.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | IListTIndexOf | Determines the index of a specific item in the IListT.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | ICollectionTIsReadOnly | Gets a value indicating whether the ICollectionT is read-only.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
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
A[FilterPanel](T_Spotfire_Dxp_Application_Filters_FilterPanel.md)references oneFilteringSchemeat a time. But severalFilteringSchemescan exist in the[Document](T_Spotfire_Dxp_Application_Document.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)