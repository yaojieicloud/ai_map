# TableGroup Class

| TableGroup Class | Spotfire 15.1 API Reference |
| --- | --- |
A specialization of the[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md), 

            representing one root group that exists within a[FilterPanel](T_Spotfire_Dxp_Application_Filters_FilterPanel.md)and that can be accessed through the[TableGroups](P_Spotfire_Dxp_Application_Filters_FilterPanel_TableGroups.md)property. In addition to the

            functionality of standard groups, the root group can contain one or more

            subgroups. Subgroups are added using the[AddNewSubGroup(String)](M_Spotfire_Dxp_Application_Filters_TableGroup_AddNewSubGroup.md)method. Additionally, the root filter group is special in the sense that

            is cannot be renamed.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.FiltersFilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md)[Spotfire.Dxp.Application.FiltersFilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md)Spotfire.Dxp.Application.FiltersTableGroupNamespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 10)] public sealed class TableGroup : FilterGroup
```

The TableGroup type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoSynchronizeFilters](P_Spotfire_Dxp_Application_Filters_TableGroup_AutoSynchronizeFilters.md) | Gets or sets a value indicating whether to auto synchronize filters handles when the FilterCollection changes. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Expanded](P_Spotfire_Dxp_Application_Filters_FilterGroup_Expanded.md) | Gets a value indicating whether this group is expanded or collapsed. This property defaults to true.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [FilterCollectionReference](P_Spotfire_Dxp_Application_Filters_TableGroup_FilterCollectionReference.md) | Gets the FilterCollection for this TableGroup. |
|   | [FilterHandles](P_Spotfire_Dxp_Application_Filters_FilterGroup_FilterHandles.md) | Gets the filter handles in this group.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsEmpty](P_Spotfire_Dxp_Application_Filters_FilterGroup_IsEmpty.md) | Gets a value indicating whether or not this group is empty.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [Items](P_Spotfire_Dxp_Application_Filters_FilterGroup_Items.md) | Gets the items.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [Name](P_Spotfire_Dxp_Application_Filters_TableGroup_Name.md) | Gets the group display name, that is, its caption.(Overrides[FilterGroupName](P_Spotfire_Dxp_Application_Filters_FilterGroup_Name.md).) |
|   | [Panel](P_Spotfire_Dxp_Application_Filters_FilterGroup_Panel.md) | Gets the FilterPanel to which this FilterGroup belongs.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [ParentGroup](P_Spotfire_Dxp_Application_Filters_FilterGroupItem_ParentGroup.md) | Gets the parent group.(Inherited from[FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md).) |
|   | [Selected](P_Spotfire_Dxp_Application_Filters_FilterGroupItem_Selected.md) | Gets a value indicating whether this FilterGroupItem is selected.(Inherited from[FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md).) |
|   | [SubGroups](P_Spotfire_Dxp_Application_Filters_TableGroup_SubGroups.md) | Gets the subgroups of this root group. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Visible](P_Spotfire_Dxp_Application_Filters_FilterGroupItem_Visible.md) | Gets or sets a value indicating whether this FilterGroupItem is visible in its FilterGroup.(Inherited from[FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add](M_Spotfire_Dxp_Application_Filters_FilterGroup_Add.md) | Adds the specified Filter to this group, a FilterHandle is created and returned.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [AddNewSubGroup](M_Spotfire_Dxp_Application_Filters_TableGroup_AddNewSubGroup.md) | Adds a new filter group with the given name as a subgroup of this group. The new group is added to the end of the list of members of this group. |
|   | [ClearFilters](M_Spotfire_Dxp_Application_Filters_FilterGroup_ClearFilters.md) | Removes all existing FilterHandle from this group.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [ClearSubGroups](M_Spotfire_Dxp_Application_Filters_TableGroup_ClearSubGroups.md) | Removes all subgroups from this group. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetFilter](M_Spotfire_Dxp_Application_Filters_FilterGroup_GetFilter.md) | Finds a filter in this group, given its Name.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [GetSubGroup](M_Spotfire_Dxp_Application_Filters_TableGroup_GetSubGroup.md) | Finds a subgroup in this group, given its Name. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InsertNewSubGroup](M_Spotfire_Dxp_Application_Filters_TableGroup_InsertNewSubGroup.md) | Creates a new filter group with the given name and inserts it as a subgroup of this group at the given position. |
|   | [Remove(Filter)](M_Spotfire_Dxp_Application_Filters_FilterGroup_Remove.md) | Removes the FilterHandle for the specified Filter from this group. If the filter is not a member of this group, calling this method will not have any effect.(Inherited from[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).) |
|   | [Remove(FilterSubGroup)](M_Spotfire_Dxp_Application_Filters_TableGroup_Remove.md) | Removes the specified subgroup from this group. If the filter is not a member of this group, it will not be removed. |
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