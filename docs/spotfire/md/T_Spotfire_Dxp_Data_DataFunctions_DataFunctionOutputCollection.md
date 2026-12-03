# DataFunctionOutputCollection Class

| DataFunctionOutputCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the declarations on how to handle the results for[OutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)s in a[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md).
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Data.DataFunctionsDataFunctionOutputCollectionNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class DataFunctionOutputCollection : DocumentNode, IEnumerable<DataFunctionOutput>, IEnumerable
```

The DataFunctionOutputCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ContainsKey](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_ContainsKey.md) | Check if there is a DataFunctionOutput for the outputParameter. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Remove](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_Remove.md) | Removes the DataFunctionOutput for the outputParameter. |
|   | [SetColumnsOutput(OutputParameter, ColumnsOutputBuilder)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetColumnsOutput.md) | Sets the output to add columns to a DataTable for the outputParameter. |
|   | [SetColumnsOutput(OutputParameter, DataTable)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetColumnsOutput_1.md) | Sets the output to add columns to a DataTable for the outputParameter. |
|   | [SetDataColumnPropertyOutput](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetDataColumnPropertyOutput.md) | Sets the output to a update a DataColumnDataProperty for the outputParameter. If the property is not present it will be created. |
|   | [SetDataTablePropertyOutput](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetDataTablePropertyOutput.md) | Sets the output to a update a DataTableDataProperty for the outputParameter. If the property is not present it will be created. |
|   | [SetDocumentPropertyOutput](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetDocumentPropertyOutput.md) | Sets the output to a update a document DataProperty for the outputParameter. If the property is not present it will be created. |
|   | [SetJoinOutput(OutputParameter, JoinOutputBuilder)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetJoinOutput.md) | Sets the output to join columns to a DataTable for the outputParameter. |
|   | [SetJoinOutput(OutputParameter, DataTable, JoinType)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetJoinOutput_1.md) | Sets the output to join columns to a DataTable for the outputParameter. |
|   | [SetPropertyOutput](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetPropertyOutput.md) | Sets the output to a update a DataProperty for the outputParameter. If the property is not present it will be created. |
|   | [SetReplaceDataOutput(OutputParameter, ReplaceDataOutputBuilder)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetReplaceDataOutput.md) | Sets the output to replace data in a new DataTable for the outputParameter. |
|   | [SetReplaceDataOutput(OutputParameter, DataTable)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetReplaceDataOutput_1.md) | Sets the output to replace data in a new DataTable for the outputParameter. |
|   | [SetRowsOutput(OutputParameter, RowsOutputBuilder)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetRowsOutput.md) | Sets the output to adding rows for the outputParameter. |
|   | [SetRowsOutput(OutputParameter, DataTable)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetRowsOutput_1.md) | Sets the output to adding rows for the outputParameter. Matching will occur automatically. |
|   | [SetTableOutput(OutputParameter, TableOutputBuilder)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetTableOutput.md) | Sets the output to create a new DataTable for the outputParameter. |
|   | [SetTableOutput(OutputParameter, String)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_SetTableOutput_1.md) | Sets the output to create a new DataTable for the outputParameter. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetValue](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_TryGetValue.md) | Tries to get a DataFunctionOutput for the outputParameter. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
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
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)[Spotfire.Dxp.Data.DataFunctionsDataFunctionOutput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput.md)[Spotfire.Dxp.Data.DataFunctionsDataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)