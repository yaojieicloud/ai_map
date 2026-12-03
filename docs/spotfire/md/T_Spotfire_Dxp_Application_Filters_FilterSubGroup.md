# FilterSubGroup Class

| FilterSubGroup Class | Spotfire 15.1 API Reference |
| --- | --- |
A specialization of the[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md), 

            representing the subgroups within a[FilterPanel](T_Spotfire_Dxp_Application_Filters_FilterPanel.md)which can

            be added to a[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md)in[TableGroups](P_Spotfire_Dxp_Application_Filters_FilterPanel_TableGroups.md). 

            New subgroups are created using the[AddNewSubGroup(String)](M_Spotfire_Dxp_Application_Filters_TableGroup_AddNewSubGroup.md)method.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.FiltersFilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md)[Spotfire.Dxp.Application.FiltersFilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md)Spotfire.Dxp.Application.FiltersFilterSubGroupNamespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class FilterSubGroup : FilterGroup
```

The FilterSubGroup type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Expanded](P_Spotfire_Dxp_Application_Filters_FilterSubGroup_Expanded.md) | Gets or sets a value indicating whether this group is expanded or collapsed. This property defaults to true. |
|   | [FilterHandles](P_Spotfire_Dxp_Application_Filters_FilterGroup_FilterHandles.md) | Gets the filter handles in this group.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsEmpty](P_Spotfire_Dxp_Application_Filters_FilterGroup_IsEmpty.md) | Gets a value indicating whether or not this group is empty.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [Items](P_Spotfire_Dxp_Application_Filters_FilterGroup_Items.md) | Gets the items.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [Name](P_Spotfire_Dxp_Application_Filters_FilterSubGroup_Name.md) | Gets the group display name, that is, its caption.(Overrides[FilterGroupName](P_Spotfire_Dxp_Application_Filters_FilterGroup_Name.md).) |
|   | [Panel](P_Spotfire_Dxp_Application_Filters_FilterGroup_Panel.md) | Gets the FilterPanel to which this FilterGroup belongs.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [ParentGroup](P_Spotfire_Dxp_Application_Filters_FilterGroupItem_ParentGroup.md) | Gets the parent group.(Inherited from[FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md).) |
|   | [Selected](P_Spotfire_Dxp_Application_Filters_FilterGroupItem_Selected.md) | Gets a value indicating whether this FilterGroupItem is selected.(Inherited from[FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Visible](P_Spotfire_Dxp_Application_Filters_FilterSubGroup_Visible.md) | Gets or sets a value indicating whether this group is visible or hidden. This property defaults to true. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add](M_Spotfire_Dxp_Application_Filters_FilterGroup_Add.md) | Adds the specified Filter to this group, a FilterHandle is created and returned.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [ClearFilters](M_Spotfire_Dxp_Application_Filters_FilterGroup_ClearFilters.md) | Removes all existing FilterHandle from this group.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetFilter](M_Spotfire_Dxp_Application_Filters_FilterGroup_GetFilter.md) | Finds a filter in this group, given its Name.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Remove](M_Spotfire_Dxp_Application_Filters_FilterGroup_Remove.md) | Removes the FilterHandle for the specified Filter from this group. If the filter is not a member of this group, calling this method will not have any effect.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [SetName](M_Spotfire_Dxp_Application_Filters_FilterSubGroup_SetName.md) | Sets the name. |
|   | [SortMembersAscending](M_Spotfire_Dxp_Application_Filters_FilterGroup_SortMembersAscending.md) | Sorts the members of this group alphabetically ascending, based on the names of the members.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [SortMembersDescending](M_Spotfire_Dxp_Application_Filters_FilterGroup_SortMembersDescending.md) | Sorts the members of this group alphabetically descending, based on the names of the members.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [ToString](M_Spotfire_Dxp_Application_Filters_FilterGroup_ToString.md) | Returns a String that represents the current Object.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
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
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)