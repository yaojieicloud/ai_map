# DataColumn Class

| DataColumn Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This is a data column which is part of a data table and

            can be used to retrieve data on row values, hierarchies and properties.

            The data column implements the[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)which is to

            be used for non-modification operations on the data column. This class

            has no public constructors, see the[DataColumnCollection](T_Spotfire_Dxp_Data_DataColumnCollection.md)class for methods which create data columns.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.DataDataColumnNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(45, 0)] public sealed class DataColumn : DocumentNode, IDataColumn
```

The DataColumn type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DataType](P_Spotfire_Dxp_Data_DataColumn_DataType.md) | Gets the data type. |
|   | [DisplayValueSettings](P_Spotfire_Dxp_Data_DataColumn_DisplayValueSettings.md) | Gets the display value settings for this column. |
|   | [Hierarchy](P_Spotfire_Dxp_Data_DataColumn_Hierarchy.md) | Gets the hierarchy of the column, this is either the hierarchy in the case of a hierarchy column or the indexed column for other columns. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsValid](P_Spotfire_Dxp_Data_DataColumn_IsValid.md) | Gets a value indicating whether the column is valid or not. |
|   | [Name](P_Spotfire_Dxp_Data_DataColumn_Name.md) | Gets or sets the name of the column. |
|   | [NameEscapedForExpression](P_Spotfire_Dxp_Data_DataColumn_NameEscapedForExpression.md) | Gets the name of the column escaped for usage in an expression. This is a utility method which uses EscapeIdentifier(String). |
|   | [Properties](P_Spotfire_Dxp_Data_DataColumn_Properties.md) | Gets the properties (metadata) of the column. |
|   | [RowValues](P_Spotfire_Dxp_Data_DataColumn_RowValues.md) | Gets the row values for the column. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Visible](P_Spotfire_Dxp_Data_DataColumn_Visible.md) | Gets or sets a value indicating whether this column should be visible in the user interface. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AsT](M_Spotfire_Dxp_Data_DataColumn_As__1.md) | Gets a representation of the DataColumn for modification of properties that are not part of a standard DataColumn. If this is a calculated column then the CalculatedColumn class can be retrieved from this method. If this is a tags column then the TagsColumn class can be retrieved and if this is a hierarchy column then the HierarchyColumn class can be retrieved. If this is a result column then the ResultColumn class can be retrieved. The classes which can be retrieved will be extended in the future. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ToString](M_Spotfire_Dxp_Data_DataColumn_ToString.md) | Returns a String that represents the current Object.(OverridesObjectToString.) |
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