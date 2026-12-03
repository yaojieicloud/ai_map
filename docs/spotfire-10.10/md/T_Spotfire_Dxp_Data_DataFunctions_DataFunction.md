# DataFunction Class

| DataFunction Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents an execution of a data function defined from a[DataFunctionDefinition](P_Spotfire_Dxp_Data_DataFunctions_DataFunction_DataFunctionDefinition.md).
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Data.DataFunctionsDataFunctionNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class DataFunction : DocumentNode
```

The DataFunction type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataFunctionDefinition](P_Spotfire_Dxp_Data_DataFunctions_DataFunction_DataFunctionDefinition.md) | Gets or sets the data function definition. |
|   | [Inputs](P_Spotfire_Dxp_Data_DataFunctions_DataFunction_Inputs.md) | Gets the inputs of the function. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataFunctions_DataFunction_Name.md) | Gets or sets the name of the function. |
|   | [NeedsRefresh](P_Spotfire_Dxp_Data_DataFunctions_DataFunction_NeedsRefresh.md) | Gets a value indicating whether the data function needs to be refreshed. |
|   | [Outputs](P_Spotfire_Dxp_Data_DataFunctions_DataFunction_Outputs.md) | Gets the outputs of the function. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [UpdateBehavior](P_Spotfire_Dxp_Data_DataFunctions_DataFunction_UpdateBehavior.md) | Gets or sets the update behavior. |
|   | [Visible](P_Spotfire_Dxp_Data_DataFunctions_DataFunction_Visible.md) | Gets or sets a value indicating whether the function is visible in the UI or not. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Execute](M_Spotfire_Dxp_Data_DataFunctions_DataFunction_Execute.md) | Asynchronously executes the data function. |
|   | [Execute(DataFunctionCompletionCallback)](M_Spotfire_Dxp_Data_DataFunctions_DataFunction_Execute_1.md) | Asynchronously executes the data function with a callback when the execution has been finished. There is no guarantee regarding timing when the function will be executed and when it has finished executing. |
|   | [ExecuteSynchronously](M_Spotfire_Dxp_Data_DataFunctions_DataFunction_ExecuteSynchronously.md) | Updates the function synchronously. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [SynchronizeWithLibrary](M_Spotfire_Dxp_Data_DataFunctions_DataFunction_SynchronizeWithLibrary.md) | Synchronize the function definition with the function definition stored in the library. |
|   | [ToString](M_Spotfire_Dxp_Data_DataFunctions_DataFunction_ToString.md) | Returns a String that represents this instance.(OverridesObjectToString.) |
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
## Remarks

---
This class describes how inputs and outputs should be handled from the function.
Instances of this class are created in the DataFunctionCollection on the DataManager.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)[DataFunctionDataFunctionDefinition](P_Spotfire_Dxp_Data_DataFunctions_DataFunction_DataFunctionDefinition.md)[Spotfire.Dxp.Data.DataFunctionsDataFunctionCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md)