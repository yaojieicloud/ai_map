# DataView Class

| DataView Class | Spotfire 15.1 API Reference |
| --- | --- |
ADataViewis a derived view which values are derived from

            a[DataTable](T_Spotfire_Dxp_Data_DataTable.md). It cannot be added to the[DataTableCollection](T_Spotfire_Dxp_Data_DataTableCollection.md). A DataView cannot be

            serialized to the document.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)Spotfire.Dxp.DataDataViewNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [NotPersistedAttribute] public sealed class DataView : DataTable
```

The DataView type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoCreateFilters](P_Spotfire_Dxp_Data_DataTable_AutoCreateFilters.md) | Gets or sets a value indicating whether to automatically create filters for new columns.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [BaseMap](P_Spotfire_Dxp_Data_DataView_BaseMap.md) | Gets the mapping between the rows in this view and in the BaseTable. |
|   | [BaseTable](P_Spotfire_Dxp_Data_DataView_BaseTable.md) | Gets the DataTable that this view is based on. |
|   | [Columns](P_Spotfire_Dxp_Data_DataTable_Columns.md) | Gets the collection of the columns that are part of this data table.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [HasValidPrimaryKey](P_Spotfire_Dxp_Data_DataTable_HasValidPrimaryKey.md) | Gets a value indicating whether the table has a valid primary key or not.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [Id](P_Spotfire_Dxp_Data_DataTable_Id.md) | Gets a unique identifier for this table.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsExternal](P_Spotfire_Dxp_Data_DataTable_IsExternal.md) | Gets a value indicating whether the data in this table is kept external.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [IsRefreshable](P_Spotfire_Dxp_Data_DataTable_IsRefreshable.md) | Obsolete.Gets a value indicating whether this table is refreshable, that is, it supports Refresh calls.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [IsRefreshableByNeed](P_Spotfire_Dxp_Data_DataTable_IsRefreshableByNeed.md) | Gets a value indicating whether this table is refreshable by need, that is, it supports RefreshOnDemandData calls and uses the NeedsRefresh property to indicate if refresh is needed.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [IsValid](P_Spotfire_Dxp_Data_DataView_IsValid.md) | Gets a value indicating whether this view is valid or not. |
|   | [Name](P_Spotfire_Dxp_Data_DataTable_Name.md) | Gets or sets the name of this table.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [NameEscapedForExpression](P_Spotfire_Dxp_Data_DataTable_NameEscapedForExpression.md) | Gets the name of the table escaped for usage in an expression. This is a utility method which uses EscapeIdentifier(String).(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [NeedsRefresh](P_Spotfire_Dxp_Data_DataTable_NeedsRefresh.md) | Gets a value indicating whether this table needs to be refreshed (by calling RefreshOnDemandData).(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [PrimaryKey](P_Spotfire_Dxp_Data_DataTable_PrimaryKey.md) | Gets or sets the primary key for this data table. The primary key is a collection of columns in this table that provides a unique combination of values for each row.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [Properties](P_Spotfire_Dxp_Data_DataTable_Properties.md) | Gets the properties describing this table.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [Refreshing](P_Spotfire_Dxp_Data_DataTable_Refreshing.md) | Gets a value indicating whether the data table is refreshing.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [RowCount](P_Spotfire_Dxp_Data_DataTable_RowCount.md) | Gets the number of rows in the columns in this table. All columns in a DataTable have the same number of rows.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [ShowColumnMatchPrompt](P_Spotfire_Dxp_Data_DataTable_ShowColumnMatchPrompt.md) | Gets or sets a value indicating whether to show a prompt for matching columns when data has been replaced.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddColumns](M_Spotfire_Dxp_Data_DataTable_AddColumns.md) | Adds columns from the columns retrieved from the dataSource using the settings in the settings parameter. Use CreateFileDataSource(String) to create a data source from a file path.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [AddRows](M_Spotfire_Dxp_Data_DataTable_AddRows.md) | Adds rows from the columns retrieved from the dataSource using the settings in the settings parameter. Use CreateFileDataSource(String) to create a data source from a file path.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [AddTransformation](M_Spotfire_Dxp_Data_DataTable_AddTransformation.md) | Adds a transformation to the table. The transformation will be applied on the source columns in the table (i.e., the columns originating from a data source or the result of an add columns or add rows operation.) Calculated columns will not be affected.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [AddTransformations](M_Spotfire_Dxp_Data_DataTable_AddTransformations.md) | Adds a sequence of transformations to the table. The transformation will be applied on the source columns in the table (i.e., the columns originating from a data source or the result of an add columns or add rows operation.) Calculated columns will not be affected.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [CanReloadAllData](M_Spotfire_Dxp_Data_DataTable_CanReloadAllData.md) | Gets a value indicating whether the data table can be reloaded using the ReloadAllData method.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [CanReloadLinkedData](M_Spotfire_Dxp_Data_DataTable_CanReloadLinkedData.md) | Gets a value indicating whether the data table can be reloaded using the ReloadLinkedData method.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [ExportDataToLibrary](M_Spotfire_Dxp_Data_DataTable_ExportDataToLibrary.md) | Export the data in the data table as a data file in the library.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GenerateSourceView](M_Spotfire_Dxp_Data_DataTable_GenerateSourceView.md) | Generates a SourceView representing DataOperations performed to construct this data table.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [GetDistinctRows](M_Spotfire_Dxp_Data_DataTable_GetDistinctRows.md) | Gets the distinct rows for the specified cursors. Note that this method is not supported for external data tables.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [GetMethods](M_Spotfire_Dxp_Data_DataTable_GetMethods.md) | Gets the methods that can be used in expressions on this table.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [GetRows(DataValueCursor)](M_Spotfire_Dxp_Data_DataTable_GetRows.md) | Enumerates all rows for the columns specified by the given valueCursors.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [GetRows(IEnumerableInt32, DataValueCursor)](M_Spotfire_Dxp_Data_DataTable_GetRows_1.md) | Enumerates a subset of the rows for the columns specified by the given CopyvalueCursorsAddLanguageTabSet("ID0EABBA0HB0EDA");s.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Refresh](M_Spotfire_Dxp_Data_DataTable_Refresh.md) | Obsolete.Refreshes this table to be up-to-date with the current settings. This will reload data from the DataSource or recalculate depending on the type of table.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [RefreshOnDemandData](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData.md) | Refreshes data that depends on other data and is not automatically updated. This includes on-demand data with manual refresh, data functions with update behavior Manual and calculations with update behavior Invalidate.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [RefreshOnDemandData(Action)](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData_1.md) | Refreshes data that depends on other data and is not automatically updated. This includes on-demand data with manual refresh, data functions with update behavior Manual and calculations with update behavior Invalidate.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [ReloadAllData](M_Spotfire_Dxp_Data_DataTable_ReloadAllData.md) | Reloads all data in this data table including data sources set to store their data.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [ReloadLinkedData](M_Spotfire_Dxp_Data_DataTable_ReloadLinkedData.md) | Reloads only linked data in this data table.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [RemoveRows](M_Spotfire_Dxp_Data_DataTable_RemoveRows.md) | Remove rows from this table.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [ReplaceData](M_Spotfire_Dxp_Data_DataTable_ReplaceData.md) | Replace the data in the table with the columns in the data source. Use CreateFileDataSource(String) to create a data source from a file path.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
|   | [Select](M_Spotfire_Dxp_Data_DataTable_Select.md) | Returns the rows that matches the where clause expression. The expression must be a boolean Spotfire expression.(Inherited from[DataTable](T_Spotfire_Dxp_Data_DataTable.md).) |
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
It is not possible to create aDataViewdirectly, instead the[PersistentDataView](T_Spotfire_Dxp_Data_PersistentDataView.md)class can be used to handle the creation.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)