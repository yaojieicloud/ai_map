# ItemFilter Class

| ItemFilter Class | Spotfire 15.1 API Reference |
| --- | --- |
Representation of anItemFilter. The item filter has the ability to 

            filter on a single value in the column that is applies on. The value

            that is being filtered on is given by[Value](P_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_Value.md).
In addition to the distinct values in the DataColumnReference, the Item Filter can filter on the special values given by the ItemFiltering enumeration. The All value is the default value of an Item Filter. The None value is the last value in an Item Filter. The Empty value is only used when the filter column contains empty values.

## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.FiltersFilterBase](T_Spotfire_Dxp_Application_Filters_FilterBase.md)[Spotfire.Dxp.Application.FiltersColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md)[Spotfire.Dxp.Application.FiltersSingleValueColumnFilter](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md)Spotfire.Dxp.Application.FiltersItemFilterNamespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(0, 1)] [ToolContextAttribute] public sealed class ItemFilter : SingleValueColumnFilter
```

The ItemFilter type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AllowAll](P_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_AllowAll.md) | Get or set a value indicating whether All is allowed in this filter. If the filter value is All when AllowAll is set to false, the filter value will be set to None. If AllowAll is false, Reset or setting the value to All will have no effect.(Inherited from[SingleValueColumnFilter](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md).) |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataColumnReference](P_Spotfire_Dxp_Application_Filters_ColumnFilter_DataColumnReference.md) | Gets the column instance associated with this filter.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | [HasEmptyValues](P_Spotfire_Dxp_Application_Filters_ColumnFilter_HasEmptyValues.md) | Gets a value indicating whether the referenced column has any invalid rows.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ShowNone](P_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_ShowNone.md) | Get or set a value indicating whether None is shown in the filter. Even if None is hidden, it may still be set in the filter.(Inherited from[SingleValueColumnFilter](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Filters_ItemFilter_TypeId.md) | Gets the type id.(Overrides[FilterBaseTypeId](P_Spotfire_Dxp_Application_Filters_FilterBase_TypeId.md).) |
|   | [Value](P_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_Value.md) | Gets or sets the filtered value.(Inherited from[SingleValueColumnFilter](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md).) |
|   | [Values](P_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_Values.md) | Gets a list of allowed values.(Inherited from[SingleValueColumnFilter](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetPropertyValue](M_Spotfire_Dxp_Application_Filters_ColumnFilter_GetPropertyValue.md) | Gets the value of a specified property.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasPropertyValue](M_Spotfire_Dxp_Application_Filters_ColumnFilter_HasPropertyValue.md) | Checks if there is a valid value for a specified property.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | [Reset](M_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_Reset.md) | Resets the filter to include all values.(Inherited from[SingleValueColumnFilter](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md).) |
|   | [ToString](M_Spotfire_Dxp_Application_Filters_ItemFilter_ToString.md) | Gets a text representation of this filter.(Overrides[SingleValueColumnFilterToString](M_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_ToString.md).) |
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