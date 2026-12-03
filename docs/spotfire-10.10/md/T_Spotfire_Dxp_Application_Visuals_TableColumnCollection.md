# TableColumnCollection Class

| TableColumnCollection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TableColumnCollection class.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.VisualsTableColumnCollectionNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(26, 0)] public sealed class TableColumnCollection : DocumentNode, IEnumerable<TableColumn>, IEnumerable
```

The TableColumnCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_TableColumnCollection_Count.md) | Gets the count. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add(DataColumn)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_Add.md) | Adds a table plot column for the specified data column. |
|   | [Add(VirtualColumn)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_Add_2.md) | Adds a table plot column for the specified virtual column. |
|   | [Add(DataColumn, TypeIdentifier)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_Add_1.md) | Adds a table plot column with a value renderer for the specified data column. |
|   | [Add(VirtualColumn, TypeIdentifier)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_Add_3.md) | Adds a table plot column with a value renderer for the specified virtual column. |
|   | [AddRange(IEnumerableDataColumn)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_AddRange.md) | Adds multiple data columns to the table plot. |
|   | [AddRange(IEnumerableVirtualColumn)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_AddRange_1.md) | Adds multiple virtual columns to the table plot. |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_Clear.md) | Clears the collection. |
|   | [Contains(DataColumn)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_Contains.md) | Determines if a data column is present in the collection. |
|   | [Contains(VirtualColumn)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_Contains_1.md) | Determines if a virtual column is present in the collection. |
|   | [GetEnumerator](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Remove(DataColumn)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_Remove.md) | Removes a data column from the table plot. |
|   | [Remove(VirtualColumn)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_Remove_1.md) | Removes a virtual column from the table plot. |
|   | [SetValueRenderer(DataColumn, TypeIdentifier)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_SetValueRenderer.md) | Sets the value renderer for the plot column corresponding to a given data column. |
|   | [SetValueRenderer(VirtualColumn, TypeIdentifier)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_SetValueRenderer_1.md) | Sets the value renderer for the plot column corresponding to a given virtual column. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetTableColumn(DataColumn, TableColumn)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_TryGetTableColumn.md) | Gets the table column for a given data column provided it is present in the collection. |
|   | [TryGetTableColumn(VirtualColumn, TableColumn)](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_TryGetTableColumn_1.md) | Gets the table column for a given virtual column provided it is present in the collection. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Application_Visuals_TableColumnCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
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
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)