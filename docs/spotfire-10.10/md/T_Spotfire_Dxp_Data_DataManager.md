# DataManager Class

| DataManager Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A DataManager contains the data for an analysis.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.DataDataManagerNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(14, 0)] public sealed class DataManager : DocumentNode
```

The DataManager type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AllRows](P_Spotfire_Dxp_Data_DataManager_AllRows.md) | Gets a DataSelection which is always full for all DataTable objects. |
|   | [ColumnRelations](P_Spotfire_Dxp_Data_DataManager_ColumnRelations.md) | Gets the collection of column relations. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataFunctions](P_Spotfire_Dxp_Data_DataManager_DataFunctions.md) | Gets the data functions. |
|   | [ExpressionFunctions](P_Spotfire_Dxp_Data_DataManager_ExpressionFunctions.md) | Gets the expression functions. |
|   | [Filterings](P_Spotfire_Dxp_Data_DataManager_Filterings.md) | Gets a collection of the filtering selections that the data manager contains. |
|   | [Highlight](P_Spotfire_Dxp_Data_DataManager_Highlight.md) | Gets the highlight selection |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataManager_LoadReport.md) | Gets the DataLoadReport to retrieve information on changes that occured the DataManager was loaded using linked data. |
|   | [Markings](P_Spotfire_Dxp_Data_DataManager_Markings.md) | Gets a collection of the marking selections that the data manager contains. |
|   | [Properties](P_Spotfire_Dxp_Data_DataManager_Properties.md) | Gets the data property registry. This registry is used to modify the definition of metadata properties. |
|   | [Relations](P_Spotfire_Dxp_Data_DataManager_Relations.md) | Gets the collection of relations. |
|   | [SaveSettings](P_Spotfire_Dxp_Data_DataManager_SaveSettings.md) | Gets or sets the settings that should be used when saving the data in the DataManager. |
|   | [Tables](P_Spotfire_Dxp_Data_DataManager_Tables.md) | Gets a collection of the tables that the data manager contains. A data table is created from calculation or a data source. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateDataWriter](M_Spotfire_Dxp_Data_DataManager_CreateDataWriter.md) | Creates the data writer given the typeId. |
|   | [CreateFileDataSource](M_Spotfire_Dxp_Data_DataManager_CreateFileDataSource.md) | Creates the file data source from a path. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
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
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)