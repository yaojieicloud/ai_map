# PersistentDataView Class

| PersistentDataView Class | Spotfire 15.1 API Reference |
| --- | --- |
This is a wrapper class around a[DataView](T_Spotfire_Dxp_Data_DataView.md)which

            performs the code for serializing the[DataView](T_Spotfire_Dxp_Data_DataView.md)since a

            data view is not possible to persist.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.DataPersistentDataViewNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(13, 0)] public sealed class PersistentDataView : DocumentNode
```

The PersistentDataView type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [PersistentDataView](M_Spotfire_Dxp_Data_PersistentDataView__ctor.md) | Initializes a new instance of the PersistentDataView class. Create a new persistent data view. This is a wrapper class around a DataView which performs the creation of the view and the serialization. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [BaseSelectionReference](P_Spotfire_Dxp_Data_PersistentDataView_BaseSelectionReference.md) | Gets or sets the selection that this view is based on. This selection defines which rows of the base table should be included when calculating the values. May be null. |
|   | [BaseTableReference](P_Spotfire_Dxp_Data_PersistentDataView_BaseTableReference.md) | Gets or sets the table that the view is based on. |
|   | [ColumnExpressions](P_Spotfire_Dxp_Data_PersistentDataView_ColumnExpressions.md) | Gets or sets the column expressions. This is the same expression syntax as calculated columns. See the ColumnExpression class for utility methods in handling expressions. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataView](P_Spotfire_Dxp_Data_PersistentDataView_DataView.md) | Gets the data view that is calculated from the other parameters. |
|   | [GroupByColumns](P_Spotfire_Dxp_Data_PersistentDataView_GroupByColumns.md) | Gets or sets columns which are grouped by. The list may be empty. The columns has to be part of the baseTable/>. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [MarkingCombinationMethod](P_Spotfire_Dxp_Data_PersistentDataView_MarkingCombinationMethod.md) | Gets or sets a value indicating how the data marking selections shall be combined to limit the data show by the visualization. |
|   | [Name](P_Spotfire_Dxp_Data_PersistentDataView_Name.md) | Gets or sets the name of the view. |
|   | [SortBy](P_Spotfire_Dxp_Data_PersistentDataView_SortBy.md) | Gets or sets a list of column aliases combined with sort order to sort by. The column aliases has to match aliases of the ColumnExpressions in this view. The list may not be null, and is not mutable so you cannot modify the returned list. If no sort by configuration is provided the view will be sorted by the group by columns. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetAdditionalSelections](M_Spotfire_Dxp_Data_PersistentDataView_GetAdditionalSelections.md) | Gets the additional selections that define which rows of the base table should be included when calculating the values. These selections are used in combination with the BaseSelectionReference. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [SetAdditionalSelections](M_Spotfire_Dxp_Data_PersistentDataView_SetAdditionalSelections.md) | Sets the additional selections that define which rows of the base table should be included when calculating the values. These selections are used in combination with the BaseSelectionReference. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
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
## Remarks

---
This is the only way to create a[DataView](T_Spotfire_Dxp_Data_DataView.md)and should be used

            even if the view does not need to be persisted. If a real persistence of the view is 

            not needed then the persistent data view may be set to null after the[DataView](T_Spotfire_Dxp_Data_DataView.md)has been used.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)