# RangeFilter Class

| RangeFilter Class | Spotfire 15.1 API Reference |
| --- | --- |
Representation of a RangeFilter. Range Filters are associated with one

            data column given by the[DataColumnReference](P_Spotfire_Dxp_Application_Filters_ColumnFilter_DataColumnReference.md)property.

            The[ValueRange](P_Spotfire_Dxp_Application_Filters_RangeFilter_ValueRange.md)of the filter, represents the filtering

            performed by the filter. When the filter is created, this range is set

            to the extreme (minimum and maximum) values found in the target column.
The granularity of filtering in a RangeFilter can be adjusted using the ValueDataRange property. Narrowing this range will cause the filter to "zoom in" and only apply on the values therein. Note that this is graphically visualized in the Filter using three dots.

A Range Filter can be applied to a column independent of its value type. Nevertheless, the visual scales supported by the filter are limited by value types. For instance, the Logarithmic scale can only be applied to numeric columns. To query the valid scales on a filter, use the ValidVisualScales property.

## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.FiltersFilterBase](T_Spotfire_Dxp_Application_Filters_FilterBase.md)[Spotfire.Dxp.Application.FiltersColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md)Spotfire.Dxp.Application.FiltersRangeFilterNamespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(36, 0)] [ToolContextAttribute] public sealed class RangeFilter : ColumnFilter
```

The RangeFilter type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataColumnReference](P_Spotfire_Dxp_Application_Filters_ColumnFilter_DataColumnReference.md) | Gets the column instance associated with this filter.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | [IncludeEmpty](P_Spotfire_Dxp_Application_Filters_RangeFilter_IncludeEmpty.md) | Gets or sets a value indicating whether or not the filter should include empty value rows. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Filters_RangeFilter_TypeId.md) | Gets the type id.(Overrides[FilterBaseTypeId](P_Spotfire_Dxp_Application_Filters_FilterBase_TypeId.md).) |
|   | [ValidVisualScales](P_Spotfire_Dxp_Application_Filters_RangeFilter_ValidVisualScales.md) | Gets a read-only list containing the valid scales that can be set on this filter. |
|   | [ValueDataRange](P_Spotfire_Dxp_Application_Filters_RangeFilter_ValueDataRange.md) | Gets or sets this range filter's min and max value. |
|   | [ValueRange](P_Spotfire_Dxp_Application_Filters_RangeFilter_ValueRange.md) | Gets or sets the value range for the filter. |
|   | [VisualScale](P_Spotfire_Dxp_Application_Filters_RangeFilter_VisualScale.md) | Gets or sets the current scale transformation of the filter. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetPropertyValue](M_Spotfire_Dxp_Application_Filters_ColumnFilter_GetPropertyValue.md) | Gets the value of a specified property.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasPropertyValue](M_Spotfire_Dxp_Application_Filters_ColumnFilter_HasPropertyValue.md) | Checks if there is a valid value for a specified property.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | [Reset](M_Spotfire_Dxp_Application_Filters_RangeFilter_Reset.md) | Resets the filter to include a maximum range. This includes resetting the ValueRange and the ValueDataRange.(Overrides[FilterBaseReset](M_Spotfire_Dxp_Application_Filters_FilterBase_Reset.md).) |
|   | [ResetDataRange](M_Spotfire_Dxp_Application_Filters_RangeFilter_ResetDataRange.md) | Resets the filter data range to the extreme values in the column. |
|   | [StepBodyDown](M_Spotfire_Dxp_Application_Filters_RangeFilter_StepBodyDown.md) | Steps both low and high limit to the previous values. If the lower range is already at its minimum, calling this method will have no effect. |
|   | [StepBodyUp](M_Spotfire_Dxp_Application_Filters_RangeFilter_StepBodyUp.md) | Steps both low and high limit to the next values. If the upper range is already at its maximum, calling this method will have no effect. |
|   | [StepHighLimitDown](M_Spotfire_Dxp_Application_Filters_RangeFilter_StepHighLimitDown.md) | Steps the high limit down to previous value. |
|   | [StepHighLimitUp](M_Spotfire_Dxp_Application_Filters_RangeFilter_StepHighLimitUp.md) | Steps the high limit up to next value. |
|   | [StepLowLimitDown](M_Spotfire_Dxp_Application_Filters_RangeFilter_StepLowLimitDown.md) | Steps the low limit down to previous value. |
|   | [StepLowLimitUp](M_Spotfire_Dxp_Application_Filters_RangeFilter_StepLowLimitUp.md) | Steps the low limit up to next value. |
|   | [ToString](M_Spotfire_Dxp_Application_Filters_RangeFilter_ToString.md) | Gets a text representation of this filter.(OverridesObjectToString.) |
|   | [TrimSelection](M_Spotfire_Dxp_Application_Filters_RangeFilter_TrimSelection.md) | Trims the value range of the filter to only contain filtered values. |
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