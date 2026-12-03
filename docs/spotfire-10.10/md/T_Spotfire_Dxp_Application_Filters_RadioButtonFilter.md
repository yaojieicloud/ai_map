# RadioButtonFilter Class

| RadioButtonFilter Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Representation of the Radio Button Filter. Similar to the[ItemFilter](T_Spotfire_Dxp_Application_Filters_ItemFilter.md), this filter can filter on single values in the

            column that the filter is being applied on. Graphically, the values in

            the column are represented as radio buttons.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.FiltersFilterBase](T_Spotfire_Dxp_Application_Filters_FilterBase.md)[Spotfire.Dxp.Application.FiltersColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md)[Spotfire.Dxp.Application.FiltersSingleValueColumnFilter](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md)Spotfire.Dxp.Application.FiltersRadioButtonFilterNamespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] [ToolContextAttribute] public sealed class RadioButtonFilter : SingleValueColumnFilter
```

The RadioButtonFilter type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataColumnReference](P_Spotfire_Dxp_Application_Filters_ColumnFilter_DataColumnReference.md) | Gets the column instance associated with this filter.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | [HasEmptyValues](P_Spotfire_Dxp_Application_Filters_ColumnFilter_HasEmptyValues.md) | Gets a value indicating whether the referenced column has any invalid rows.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Filters_RadioButtonFilter_TypeId.md) | Gets the type id.(Overrides[FilterBaseTypeId](P_Spotfire_Dxp_Application_Filters_FilterBase_TypeId.md).) |
|   | [Value](P_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_Value.md) | Gets or sets the filtered value.(Inherited from[SingleValueColumnFilter](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md).) |
|   | [Values](P_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_Values.md) | Gets a list of allowed values.(Inherited from[SingleValueColumnFilter](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [GetPropertyValue](M_Spotfire_Dxp_Application_Filters_ColumnFilter_GetPropertyValue.md) | Gets the value of a specified property.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasPropertyValue](M_Spotfire_Dxp_Application_Filters_ColumnFilter_HasPropertyValue.md) | Checks if there is a valid value for a specified property.(Inherited from[ColumnFilter](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md).) |
|   | [Reset](M_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_Reset.md) | Resets the filter to include all values.(Inherited from[SingleValueColumnFilter](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md).) |
|   | [ToString](M_Spotfire_Dxp_Application_Filters_RadioButtonFilter_ToString.md) | Gets a text representation of this filter.(Overrides[SingleValueColumnFilterToString](M_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter_ToString.md).) |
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
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)