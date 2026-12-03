# DataTableCollection Class

| DataTableCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
A collection of[DataTable](T_Spotfire_Dxp_Data_DataTable.md)objects. The collection of data tables

            exists in the[DataManager](T_Spotfire_Dxp_Data_DataManager.md).
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.DataDataTableCollectionNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(20, 0)] public sealed class DataTableCollection : DocumentNode, IEnumerable<DataTable>, IEnumerable
```

The DataTableCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Data_DataTableCollection_Count.md) | Gets the number of tables. |
|   | [DefaultTableReference](P_Spotfire_Dxp_Data_DataTableCollection_DefaultTableReference.md) | Gets or sets the current default table. The value may not be set to null but will be null when there are no tables in the collection. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ItemGuid](P_Spotfire_Dxp_Data_DataTableCollection_Item.md) | Gets the table with the given Guidid. |
|   | [ItemString](P_Spotfire_Dxp_Data_DataTableCollection_Item_1.md) | Gets the table with the given name. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add(String, DataSource)](M_Spotfire_Dxp_Data_DataTableCollection_Add.md) | Create and add a DataTable from a DataSource. Use CreateFileDataSource(String) to create a DataSource from a file path. |
|   | [Add(String, DataSource, Boolean)](M_Spotfire_Dxp_Data_DataTableCollection_Add_1.md) | Create and add a DataTable from a DataSource. Use CreateFileDataSource(String) to create a DataSource from a file path. |
|   | [CanReloadAllData](M_Spotfire_Dxp_Data_DataTableCollection_CanReloadAllData.md) | Gets a value indicating whether any data tables can be reloaded using the ReloadAllData method. |
|   | [CanReloadAllData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_CanReloadAllData_1.md) | Gets a value indicating whether any of the specified data tables can be reloaded using the ReloadAllData(IEnumerableDataTable) method. |
|   | [CanReloadLinkedData](M_Spotfire_Dxp_Data_DataTableCollection_CanReloadLinkedData.md) | Gets a value indicating whether any data tables can be reloaded using the ReloadLinkedData method. |
|   | [CanReloadLinkedData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_CanReloadLinkedData_1.md) | Gets a value indicating whether any of the specified data tables can be reloaded using the ReloadLinkedData(IEnumerableDataTable) method. |
|   | [Contains(Guid)](M_Spotfire_Dxp_Data_DataTableCollection_Contains_1.md) | Check if a table with the given id exists in the collection. |
|   | [Contains(String)](M_Spotfire_Dxp_Data_DataTableCollection_Contains_2.md) | Check if a table with the given name exists in the collection. |
|   | [Contains(DataTable)](M_Spotfire_Dxp_Data_DataTableCollection_Contains.md) | Check if the dataTable exists in this collection. |
|   | [CreateUniqueName](M_Spotfire_Dxp_Data_DataTableCollection_CreateUniqueName.md) | Create a new unique table name from a suggestion. The suggested name is used if possible. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_DataTableCollection_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsValidName](M_Spotfire_Dxp_Data_DataTableCollection_IsValidName.md) | Check if the suggested table name is a valid unique name in the collection. |
|   | [Refresh](M_Spotfire_Dxp_Data_DataTableCollection_Refresh.md) | Obsolete.Refreshes the given tables in dependency order. |
|   | [RefreshAll](M_Spotfire_Dxp_Data_DataTableCollection_RefreshAll.md) | Obsolete.Refreshes the all tables in this collection. |
|   | [RefreshAsync(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_RefreshAsync.md) | Obsolete.Refreshes the given tables in dependency order. Tables that have asynchronous refresh (i.e. Data On Demand and Data Functions) and tables that depend on them will be refreshed in later transactions. |
|   | [RefreshAsync(IEnumerableDataTable, ActionException)](M_Spotfire_Dxp_Data_DataTableCollection_RefreshAsync_1.md) | Obsolete.Refreshes the given tables in dependency order. Tables that have asynchronous refresh (i.e. Data On Demand and Data Functions) and tables that depend on them will be refreshed in later transactions. |
|   | [RefreshOnDemandData](M_Spotfire_Dxp_Data_DataTableCollection_RefreshOnDemandData.md) | Refreshes data that depends on other data and is not automatically updated. This includes on-demand data with manual refresh, data functions with update behavior Manual and calculations with update behavior Invalidate. |
|   | [RefreshOnDemandData(Action)](M_Spotfire_Dxp_Data_DataTableCollection_RefreshOnDemandData_1.md) | Refreshes data that depends on other data and is not automatically updated. This includes on-demand data with manual refresh, data functions with update behavior Manual and calculations with update behavior Invalidate. |
|   | [RefreshOnDemandData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_RefreshOnDemandData_2.md) | Refreshes data that depends on other data and is not automatically updated. This includes on-demand data with manual refresh, data functions with update behavior Manual and calculations with update behavior Invalidate. |
|   | [RefreshOnDemandData(IEnumerableDataTable, Action)](M_Spotfire_Dxp_Data_DataTableCollection_RefreshOnDemandData_3.md) | Refreshes data that depends on other data and is not automatically updated. This includes on-demand data with manual refresh, data functions with update behavior Manual and calculations with update behavior Invalidate. |
|   | [ReloadAllData](M_Spotfire_Dxp_Data_DataTableCollection_ReloadAllData.md) | Reloads all data in all data tables, including embedded data tables and data sources set to store their data. |
|   | [ReloadAllData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_ReloadAllData_1.md) | Reloads all data in the specified data tables, including embedded data tables and data sources set to store their data. |
|   | [ReloadLinkedData](M_Spotfire_Dxp_Data_DataTableCollection_ReloadLinkedData.md) | Reloads only linked data in all data tables. Embedded data tables and data sources set to store their data will be ignored. |
|   | [ReloadLinkedData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_ReloadLinkedData_1.md) | Reloads only linked data in the specified data tables. Embedded data tables and data sources set to store their data will be ignored. |
|   | [Remove(String)](M_Spotfire_Dxp_Data_DataTableCollection_Remove_1.md) | Remove the DataTable with the given name from the collection. |
|   | [Remove(DataTable)](M_Spotfire_Dxp_Data_DataTableCollection_Remove.md) | Remove the dataTable from the collection. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetValue(Guid, DataTable)](M_Spotfire_Dxp_Data_DataTableCollection_TryGetValue.md) | Try to get a DataTable with a given id. |
|   | [TryGetValue(String, DataTable)](M_Spotfire_Dxp_Data_DataTableCollection_TryGetValue_1.md) | Try to get a DataTable with a given name. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_DataTableCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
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
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)