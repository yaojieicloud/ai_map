# CheckBoxHierarchyFilter Class

| CheckBoxHierarchyFilter Class | Spotfire 15.1 API Reference |
| --- | --- |
Representation of the Check Box Hierarchy Filter.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.FiltersFilterBase](T_Spotfire_Dxp_Application_Filters_FilterBase.md)[Spotfire.Dxp.Application.FiltersHierarchyFilter](T_Spotfire_Dxp_Application_Filters_HierarchyFilter.md)Spotfire.Dxp.Application.FiltersCheckBoxHierarchyFilterNamespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(21, 0)] [ToolContextAttribute] public sealed class CheckBoxHierarchyFilter : HierarchyFilter
```

The CheckBoxHierarchyFilter type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataColumnReference](P_Spotfire_Dxp_Application_Filters_HierarchyFilter_DataColumnReference.md) | Gets the DataColumn instance associated with this filter.(Inherited from[HierarchyFilter](T_Spotfire_Dxp_Application_Filters_HierarchyFilter.md).) |
|   | [HasFixedHeight](P_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_HasFixedHeight.md) | Gets or sets a value indicating whether the height of the filter is fixed. If the number of items does not fit within the specified height then a scrollbar is added. |
|   | [Height](P_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_Height.md) | Gets or sets the number of lines to show in the UI list box. This setting only has an effect if HasFixedHeight is true. |
|   | [Hierarchy](P_Spotfire_Dxp_Application_Filters_HierarchyFilter_Hierarchy.md) | Gets the DataHierarchy instance associated with this filter.(Inherited from[HierarchyFilter](T_Spotfire_Dxp_Application_Filters_HierarchyFilter.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SearchAllLevels](P_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_SearchAllLevels.md) | Gets or sets a value indicating whether the search should be performed in all levels in the hierarchy. |
|   | [SearchExpression](P_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_SearchExpression.md) | Gets or sets the search expression that determines which values are to be shown in the user interface. This property does not affect which rows are filtered out. |
|   | [SearchFieldVisible](P_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_SearchFieldVisible.md) | Gets or sets a value indicating whether the search field should be visible in the UI or not. |
|   | [SearchLevel](P_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_SearchLevel.md) | Gets or sets the level in the hierarhcy where the search is performed. This value has an affect only if SearchAllLevels is false. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_TypeId.md) | Gets the type id.(Overrides[FilterBaseTypeId](P_Spotfire_Dxp_Application_Filters_FilterBase_TypeId.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Check(DistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_Check.md) | Checks the node with path nodePath. |
|   | [Check(ListDistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_Check_1.md) | Checks the node with path nodePath. |
|   | [CheckAllNodes](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_CheckAllNodes.md) | Checks all nodes in this filter. |
|   | [Collapse(DistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_Collapse.md) | Collapses the specified node path. |
|   | [Collapse(ListDistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_Collapse_1.md) | Collapses the specified node path. |
|   | [Expand(DistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_Expand.md) | Expands the specified node path. |
|   | [Expand(ListDistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_Expand_1.md) | Expands the specified node path. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetPropertyValue](M_Spotfire_Dxp_Application_Filters_HierarchyFilter_GetPropertyValue.md) | Gets the value of a specified property.(Inherited from[HierarchyFilter](T_Spotfire_Dxp_Application_Filters_HierarchyFilter.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasPropertyValue](M_Spotfire_Dxp_Application_Filters_HierarchyFilter_HasPropertyValue.md) | Checks if there is a valid value for a specified property.(Inherited from[HierarchyFilter](T_Spotfire_Dxp_Application_Filters_HierarchyFilter.md).) |
|   | [IsChecked(DistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_IsChecked.md) | Determines whether the node at nodePath is checked or unchecked. |
|   | [IsChecked(ListDistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_IsChecked_1.md) | Determines whether the node at nodePath is checked or unchecked. |
|   | [IsExpanded(DistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_IsExpanded.md) | Determines whether the specified node path is expanded. |
|   | [IsExpanded(ListDistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_IsExpanded_1.md) | Determines whether the specified node path is expanded. |
|   | [Reset](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_Reset.md) | Resets the filter, so that it no longer filters out any rows.(Overrides[FilterBaseReset](M_Spotfire_Dxp_Application_Filters_FilterBase_Reset.md).) |
|   | [ToString](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_ToString.md) | Returns a string that represents the current object.(OverridesObjectToString.) |
|   | [UnCheck(DistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_UnCheck.md) | Unchecks the node with path nodePath. |
|   | [UnCheck(ListDistinctDataValue)](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_UnCheck_1.md) | Unchecks the node with path nodePath. |
|   | [UncheckAllNodes](M_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_UncheckAllNodes.md) | Unchecks all nodes in this filter. Doing so causes all data values to be filtered out. |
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