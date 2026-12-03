# DataProperty Class

| DataProperty Class | Spotfire 15.1 API Reference |
| --- | --- |
Definition of a data property.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.DataDataPropertyNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(11, 10)] public sealed class DataProperty : DocumentNode
```

The DataProperty type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Attributes](P_Spotfire_Dxp_Data_DataProperty_Attributes.md) | Gets the attributes of the data property. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DefaultAttributes](P_Spotfire_Dxp_Data_DataProperty_DefaultAttributes.md) | Gets the default attributes for a custom data property: IsPersistent, IsVisible, IsEditable. |
|   | [Description](P_Spotfire_Dxp_Data_DataProperty_Description.md) | Gets a description of the property. |
|   | [HasDefaultValue](P_Spotfire_Dxp_Data_DataProperty_HasDefaultValue.md) | Gets a value indicating whether this property has a default value. |
|   | [HasInheritedType](P_Spotfire_Dxp_Data_DataProperty_HasInheritedType.md) | Gets a value indicating whether the property has a value type that is derived from the container. For example, a column property that is a list of column values. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsCalculated](P_Spotfire_Dxp_Data_DataProperty_IsCalculated.md) | Gets a value indicating whether the property value is calculated or derived from the context. |
|   | [IsListValued](P_Spotfire_Dxp_Data_DataProperty_IsListValued.md) | Gets a value indicating whether the property takes multiple values (the value is an array). |
|   | [IsPropagated](P_Spotfire_Dxp_Data_DataProperty_IsPropagated.md) | Gets a value indicating whether the property shall be copied to objects derived from the container. For example, a column property that is propagated to a derived data view. |
|   | [IsStandard](P_Spotfire_Dxp_Data_DataProperty_IsStandard.md) | Gets a value indicating whether this is a standard data property. |
|   | [IsUserEditable](P_Spotfire_Dxp_Data_DataProperty_IsUserEditable.md) | Gets a value indicating whether the property value can be edited by the user. |
|   | [IsUserVisible](P_Spotfire_Dxp_Data_DataProperty_IsUserVisible.md) | Gets a value indicating whether the property can be displayed in the Data Properties UI. |
|   | [Name](P_Spotfire_Dxp_Data_DataProperty_Name.md) | Gets or sets the name of the data property. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Value](P_Spotfire_Dxp_Data_DataProperty_Value.md) | Gets or sets the default value of the data property. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateCustomPrototype(String, DataType, DataPropertyAttributes)](M_Spotfire_Dxp_Data_DataProperty_CreateCustomPrototype.md) | Creates a prototype for a custom data property. |
|   | [CreateCustomPrototype(String, Object, DataType, DataPropertyAttributes)](M_Spotfire_Dxp_Data_DataProperty_CreateCustomPrototype_1.md) | Creates a prototype for a custom data property. |
|   | [CreateCustomPrototype(String, String, Object, DataType, DataPropertyAttributes)](M_Spotfire_Dxp_Data_DataProperty_CreateCustomPrototype_2.md) | Creates a prototype for a custom data property. |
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
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)