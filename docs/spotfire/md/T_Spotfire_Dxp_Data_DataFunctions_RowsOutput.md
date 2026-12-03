# RowsOutput Class

| RowsOutput Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the settings for the handling of a[OutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)of

            a[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md). This class will add rows to an existing table when first executed and

            when updated it will either update those rows or add new rows depending on the settings.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Data.DataFunctionsDataFunctionOutput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput.md)Spotfire.Dxp.Data.DataFunctionsRowsOutputNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class RowsOutput : DataFunctionOutput
```

The RowsOutput type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataTableReference](P_Spotfire_Dxp_Data_DataFunctions_RowsOutput_DataTableReference.md) | Gets the table reference of the table to add rows to. |
|   | [IgnoredColumns](P_Spotfire_Dxp_Data_DataFunctions_RowsOutput_IgnoredColumns.md) | Gets the columns not included in the mapping or the additional columns from the output that should be ignored. |
|   | [InputToAdaptSelectionFrom](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput_InputToAdaptSelectionFrom.md) | Gets the input whose selections should be used to map output rows back into the application.(Inherited from[DataFunctionOutput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Map](P_Spotfire_Dxp_Data_DataFunctions_RowsOutput_Map.md) | Gets a map matching columns from the original table to columns in the output. |
|   | [NewRowSourceValue](P_Spotfire_Dxp_Data_DataFunctions_RowsOutput_NewRowSourceValue.md) | Gets the value that new elements in the row source column should get. |
|   | [OriginalRowSourceValue](P_Spotfire_Dxp_Data_DataFunctions_RowsOutput_OriginalRowSourceValue.md) | Gets the value that the existing elements in the row source column should get. |
|   | [ReplaceRowsWhenUpdating](P_Spotfire_Dxp_Data_DataFunctions_RowsOutput_ReplaceRowsWhenUpdating.md) | Gets a value indicating whether the rows produced the first time should be replaced when executing a second time. If false the old rows will become embedded and the new rows added. |
|   | [RowSourceColumn](P_Spotfire_Dxp_Data_DataFunctions_RowsOutput_RowSourceColumn.md) | Gets the column in the table that will be created to indicate the source of the rows.. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transformations](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput_Transformations.md) | Gets the transformations for this output mapping.(Inherited from[DataFunctionOutput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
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
|   | [ITransactionsExecuteInvisibleTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction2.md) | Implements ExecuteInvisibleTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction2.md) | Implements ExecuteStickyTransaction(Guid, Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction2.md) | Implements ExecuteTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Remarks

---
Instance of this class is created in the[DataFunctionOutputCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)[Spotfire.Dxp.Data.DataFunctionsRowsOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_RowsOutputBuilder.md)