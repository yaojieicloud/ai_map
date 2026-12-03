# ListBoxFilter Class

| ListBoxFilter Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a list box filter. A list box filter allows multiple selection and searching

            while preserving space. This filter can handle a large amount of categorical values.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.FiltersFilterBase](T_Spotfire_Dxp_Application_Filters_FilterBase.md)[Spotfire.Dxp.Application.FiltersColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md)Spotfire.Dxp.Application.FiltersListBoxFilterNamespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(66, 0)] [ToolContextAttribute] public sealed class ListBoxFilter : ColumnFilter
```

The ListBoxFilter type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CheckBoxModeEnabled](P_Spotfire_Dxp_Application_Filters_ListBoxFilter_CheckBoxModeEnabled.md) | Gets or sets a value indicating whether this instance should use check boxes to indicate filtered items. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataColumnReference](P_Spotfire_Dxp_Application_Filters_ColumnFilter_DataColumnReference.md) | Gets the column instance associated with this filter.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | [HasEmptyValues](P_Spotfire_Dxp_Application_Filters_ColumnFilter_HasEmptyValues.md) | Gets a value indicating whether the referenced column has any invalid rows.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | [Height](P_Spotfire_Dxp_Application_Filters_ListBoxFilter_Height.md) | Gets or sets the number of lines to show in the UI list box. |
|   | [IncludeAllValues](P_Spotfire_Dxp_Application_Filters_ListBoxFilter_IncludeAllValues.md) | Gets or sets a value indicating whether all values should be included or not. True if filtering should include all values, if this property is set to to true then this overrides the SelectedValues list. If this property is set then empty values are included regardless of the IncludeEmpty setting. |
|   | [IncludeEmpty](P_Spotfire_Dxp_Application_Filters_ListBoxFilter_IncludeEmpty.md) | Gets or sets a value indicating whether we should include empty values or not. If this is true then the empty values in this column will not be filtered out by this filter, otherwise the empty values will be filtered out by this filter. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SearchExpression](P_Spotfire_Dxp_Application_Filters_ListBoxFilter_SearchExpression.md) | Gets or sets the search expression that determines which values are to be shown in the user interface. This property does not affect which rows are filtered out. |
|   | [SearchFieldVisible](P_Spotfire_Dxp_Application_Filters_ListBoxFilter_SearchFieldVisible.md) | Gets or sets a value indicating whether the search field should be visible in the UI or not. |
|   | [SelectedValues](P_Spotfire_Dxp_Application_Filters_ListBoxFilter_SelectedValues.md) | Gets a read-only collection of the currently selected values. |
|   | [ShowAll](P_Spotfire_Dxp_Application_Filters_ListBoxFilter_ShowAll.md) | Gets or sets a value indicating whether (All) is shown in the filter or not. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetPropertyValue](M_Spotfire_Dxp_Application_Filters_ColumnFilter_GetPropertyValue.md) | Gets the value of a specified property.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasPropertyValue](M_Spotfire_Dxp_Application_Filters_ColumnFilter_HasPropertyValue.md) | Checks if there is a valid value for a specified property.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | [IsSelected](M_Spotfire_Dxp_Application_Filters_ListBoxFilter_IsSelected.md) | Check if a value is selected or not. |
|   | [SetSelection(IEnumerableObject)](M_Spotfire_Dxp_Application_Filters_ListBoxFilter_SetSelection.md) | Select the given values, this will remove all previously selected values. Note that the IncludeAllValues property needs to be set to false in order for this selection to affect the filtering. |
|   | [SetSelection(Object)](M_Spotfire_Dxp_Application_Filters_ListBoxFilter_SetSelection_1.md) | Select the given values, this will remove all previously selected values. Note that the IncludeAllValues property needs to be set to false in order for this selection to affect the filtering. |
|   | [ToString](M_Spotfire_Dxp_Application_Filters_ListBoxFilter_ToString.md) | Returns a String that represents this instance.(OverridesObjectToString.) |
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