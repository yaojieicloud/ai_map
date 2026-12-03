# DataColumnCollection Class

| DataColumnCollection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This is a collection of[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)columns in a[DataTable](T_Spotfire_Dxp_Data_DataTable.md). This class is used

            to retrieve columns and to add new columns.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.DataDataColumnCollectionNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(4, 0)] public sealed class DataColumnCollection : DocumentNode, IEnumerable<DataColumn>, IEnumerable
```

The DataColumnCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Data_DataColumnCollection_Count.md) | Gets the number of columns in the collection. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ItemInt32](P_Spotfire_Dxp_Data_DataColumnCollection_Item.md) | Get a column with a given index. |
|   | [ItemString](P_Spotfire_Dxp_Data_DataColumnCollection_Item_1.md) | Get a column with the given name. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddCalculatedColumn](M_Spotfire_Dxp_Data_DataColumnCollection_AddCalculatedColumn.md) | Add a new calculated column. |
|   | [AddHierarchyColumn](M_Spotfire_Dxp_Data_DataColumnCollection_AddHierarchyColumn.md) | Add a new hierarchy column. |
|   | [AddTagsColumn](M_Spotfire_Dxp_Data_DataColumnCollection_AddTagsColumn.md) | Add a new tags column. |
|   | [Contains](M_Spotfire_Dxp_Data_DataColumnCollection_Contains.md) | Check if this collection contains a column with the given name. |
|   | [CreateUniqueName](M_Spotfire_Dxp_Data_DataColumnCollection_CreateUniqueName.md) | Create a new unique column name from a suggestion. The suggested name is used if possible. |
|   | [FindAll(String)](M_Spotfire_Dxp_Data_DataColumnCollection_FindAll_1.md) | Find all columns which matches the given search pattern. For search syntax see TIBCO Spotfire user manual. |
|   | [FindAll(PredicateDataColumn)](M_Spotfire_Dxp_Data_DataColumnCollection_FindAll.md) | Find all columns satisfying the Predicate. |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_DataColumnCollection_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsValidName](M_Spotfire_Dxp_Data_DataColumnCollection_IsValidName.md) | Check if the suggested column name is a valid unique name in the collection. |
|   | [Remove(IEnumerableString)](M_Spotfire_Dxp_Data_DataColumnCollection_Remove_2.md) | Remove the columns with the given names. |
|   | [Remove(String)](M_Spotfire_Dxp_Data_DataColumnCollection_Remove_3.md) | Remove the column with the given name. |
|   | [Remove(DataColumn)](M_Spotfire_Dxp_Data_DataColumnCollection_Remove.md) | Remove the column from this collection. |
|   | [Remove(IEnumerableDataColumn)](M_Spotfire_Dxp_Data_DataColumnCollection_Remove_1.md) | Remove columns from this collection. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetValue](M_Spotfire_Dxp_Data_DataColumnCollection_TryGetValue.md) | Try to get a column with a given name. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_DataColumnCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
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