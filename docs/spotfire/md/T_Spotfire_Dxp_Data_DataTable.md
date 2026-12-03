# DataTable Class

| DataTable Class | Spotfire 15.1 API Reference |
| --- | --- |
ADataTableis a collection of columns and metadata.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.DataDataTable[Spotfire.Dxp.DataDataView](T_Spotfire_Dxp_Data_DataView.md)Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(67, 0)] public class DataTable : DocumentNode
```

The DataTable type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataTable](M_Spotfire_Dxp_Data_DataTable__ctor.md) | Initializes a new instance of the DataTable class. Implements ISerializable. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoCreateFilters](P_Spotfire_Dxp_Data_DataTable_AutoCreateFilters.md) | Gets or sets a value indicating whether to automatically create filters for new columns. |
|   | [Columns](P_Spotfire_Dxp_Data_DataTable_Columns.md) | Gets the collection of the columns that are part of this data table. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [HasValidPrimaryKey](P_Spotfire_Dxp_Data_DataTable_HasValidPrimaryKey.md) | Gets a value indicating whether the table has a valid primary key or not. |
|   | [Id](P_Spotfire_Dxp_Data_DataTable_Id.md) | Gets a unique identifier for this table. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsExternal](P_Spotfire_Dxp_Data_DataTable_IsExternal.md) | Gets a value indicating whether the data in this table is kept external. |
|   | [IsRefreshable](P_Spotfire_Dxp_Data_DataTable_IsRefreshable.md) | Obsolete.Gets a value indicating whether this table is refreshable, that is, it supports Refresh calls. |
|   | [IsRefreshableByNeed](P_Spotfire_Dxp_Data_DataTable_IsRefreshableByNeed.md) | Gets a value indicating whether this table is refreshable by need, that is, it supports RefreshOnDemandData calls and uses the NeedsRefresh property to indicate if refresh is needed. |
|   | [Name](P_Spotfire_Dxp_Data_DataTable_Name.md) | Gets or sets the name of this table. |
|   | [NameEscapedForExpression](P_Spotfire_Dxp_Data_DataTable_NameEscapedForExpression.md) | Gets the name of the table escaped for usage in an expression. This is a utility method which uses EscapeIdentifier(String). |
|   | [NeedsRefresh](P_Spotfire_Dxp_Data_DataTable_NeedsRefresh.md) | Gets a value indicating whether this table needs to be refreshed (by calling RefreshOnDemandData). |
|   | [PrimaryKey](P_Spotfire_Dxp_Data_DataTable_PrimaryKey.md) | Gets or sets the primary key for this data table. The primary key is a collection of columns in this table that provides a unique combination of values for each row. |
|   | [Properties](P_Spotfire_Dxp_Data_DataTable_Properties.md) | Gets the properties describing this table. |
|   | [Refreshing](P_Spotfire_Dxp_Data_DataTable_Refreshing.md) | Gets a value indicating whether the data table is refreshing. |
|   | [RowCount](P_Spotfire_Dxp_Data_DataTable_RowCount.md) | Gets the number of rows in the columns in this table. All columns in a DataTable have the same number of rows. |
|   | [ShowColumnMatchPrompt](P_Spotfire_Dxp_Data_DataTable_ShowColumnMatchPrompt.md) | Gets or sets a value indicating whether to show a prompt for matching columns when data has been replaced. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddColumns](M_Spotfire_Dxp_Data_DataTable_AddColumns.md) | Adds columns from the columns retrieved from the dataSource using the settings in the settings parameter. Use CreateFileDataSource(String) to create a data source from a file path. |
|   | [AddRows](M_Spotfire_Dxp_Data_DataTable_AddRows.md) | Adds rows from the columns retrieved from the dataSource using the settings in the settings parameter. Use CreateFileDataSource(String) to create a data source from a file path. |
|   | [AddTransformation](M_Spotfire_Dxp_Data_DataTable_AddTransformation.md) | Adds a transformation to the table. The transformation will be applied on the source columns in the table (i.e., the columns originating from a data source or the result of an add columns or add rows operation.) Calculated columns will not be affected. |
|   | [AddTransformations](M_Spotfire_Dxp_Data_DataTable_AddTransformations.md) | Adds a sequence of transformations to the table. The transformation will be applied on the source columns in the table (i.e., the columns originating from a data source or the result of an add columns or add rows operation.) Calculated columns will not be affected. |
|   | [CanReloadAllData](M_Spotfire_Dxp_Data_DataTable_CanReloadAllData.md) | Gets a value indicating whether the data table can be reloaded using the ReloadAllData method. |
|   | [CanReloadLinkedData](M_Spotfire_Dxp_Data_DataTable_CanReloadLinkedData.md) | Gets a value indicating whether the data table can be reloaded using the ReloadLinkedData method. |
|   | [CreateEventRelay(PropertyName, StatelessDependencyDeclarer)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateEventRelay.md) | Creates an event relay. An event relay is a property in the document model which propagates event. An event is raised for the event relay whenever when the trigger returned by the specified dependencyDeclarer fires.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateEventRelay(PropertyName, StatelessDependencyDeclarer, EventRelayMode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateEventRelay_1.md) | Creates an event relay. An event relay is a property in the document model which propagates event. An event is raised for the event relay whenever when the trigger returned by the specified dependencyDeclarer fires.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyT(PropertyName, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1_1.md) | Creates an UndoableListT and assigns it to the specified field. The UndoableListT will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyT(PropertyName, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1_3.md) | Creates an UndoableSetT and assigns it to the specified field. The UndoableSetT will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyTNode(PropertyName, UndoableCrossReferencePropertyTNode, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1.md) | Creates an UndoableCrossReferencePropertyT and assigns it to the specified field. The UndoableCrossReferencePropertyT will have the specified propertyName and initialValue.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyT(PropertyName, UndoablePropertyT, T)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1_2.md) | Creates an UndoablePropertyT and assigns it to the specified field. The UndoablePropertyT will have the specified propertyName and initialValue.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyTKey, TValue(PropertyName, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__2_1.md) | Creates an UndoableDictionaryTKey, TValue and assigns it to the specified field. The UndoableDictionaryTKey, TValue will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyTKey, TNode(PropertyName, PropertyName, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__2.md) | Creates an UndoableKeyedCollectionTKey, TNode and assigns it to the specified field. The UndoableKeyedCollectionTKey, TNode will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateReadOnlyProperty__1.md) | Creates a read-only property of type T and assigns it to the specified field.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateRuntimeConstantT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateRuntimeConstant__1.md) | Creates a runtime constant. A runtime constant is a property in the document model whose value is computed once when first accessed. The value is then disposed along with the DocumentNode.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateRuntimePropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateRuntimeProperty__1.md) | Creates a RuntimePropertyT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeclareInternalEventHandlers](M_Spotfire_Dxp_Data_DataTable_DeclareInternalEventHandlers.md) | Declares internal event handlers.(Overrides[DocumentNodeDeclareInternalEventHandlers(InternalEventManager)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeclareInternalEventHandlers.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableCrossReferencePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1.md) | Deserializes an UndoableCrossReferencePropertyT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_1.md) | Deserializes an UndoableListT with value of type T stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoablePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_2.md) | Deserializes an UndoablePropertyT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_3.md) | Deserializes an UndoableSetT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyTKey, TValue(SerializationInfo, StreamingContext, PropertyName, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__2_1.md) | Deserializes an UndoableDictionaryTKey, TValue stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyTKey, TNode(SerializationInfo, StreamingContext, PropertyName, PropertyName, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__2.md) | Deserializes an UndoableKeyedCollectionTKey, TNode stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializeReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeReadOnlyProperty__1.md) | Deserializes a read-only property of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DuplicateSubtreeT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DuplicateSubtree__1.md) | Returns a copy of the sub tree spanned from this node that has the same outwards non-owning references. The returned copy will be in state New and is intended to be attached to the document immediately.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ExportDataToLibrary](M_Spotfire_Dxp_Data_DataTable_ExportDataToLibrary.md) | Export the data in the data table as a data file in the library. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GenerateSourceView](M_Spotfire_Dxp_Data_DataTable_GenerateSourceView.md) | Generates a SourceView representing DataOperations performed to construct this data table. |
|   | [GetDistinctRows](M_Spotfire_Dxp_Data_DataTable_GetDistinctRows.md) | Gets the distinct rows for the specified cursors. Note that this method is not supported for external data tables. |
|   | [GetMethods](M_Spotfire_Dxp_Data_DataTable_GetMethods.md) | Gets the methods that can be used in expressions on this table. |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataTable_GetObjectData.md) | Implements ISerializable.(Overrides[DocumentNodeGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetObjectData.md).) |
|   | [GetPersistedTypeName](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetPersistedTypeName.md) | Can be used in the deserialization constructor to get the type name that the class corresponding to this class had when it was originally serialized. Will return null if the specified caller type has no correspondence in the serialized information(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetPersistedVersion](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetPersistedVersion.md) | Can be used in the deserialization constructor to get the persistence version that this class was marked with when it was originally serialized. Will return null if the specified caller type has no correspondence in the serialized information(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetRows(DataValueCursor)](M_Spotfire_Dxp_Data_DataTable_GetRows.md) | Enumerates all rows for the columns specified by the given valueCursors. |
|   | [GetRows(IEnumerableInt32, DataValueCursor)](M_Spotfire_Dxp_Data_DataTable_GetRows_1.md) | Enumerates a subset of the rows for the columns specified by the given CopyvalueCursorsAddLanguageTabSet("ID0EABBE0UB0EDA");s. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InternalTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_InternalTransaction.md) | Starts an internal transaction on the document model by executing the specified executor delegate.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OnConfigure](M_Spotfire_Dxp_Data_DataTable_OnConfigure.md) | This method is only kept for backward compatibility.(Overrides[DocumentNodeOnConfigure](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnConfigure.md).) |
|   | [OnConfigured](M_Spotfire_Dxp_Data_DataTable_OnConfigured.md) | Allows a node to configure itself to the surrounding document.(Overrides[DocumentNodeOnConfigured](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnConfigured.md).) |
|   | [OnReconfigure](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnReconfigure.md) | Allows a node to reconfigure itself to a new part of the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [OnReconfigured](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnReconfigured.md) | Allows a node to reconfigure itself to a new part of the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Refresh](M_Spotfire_Dxp_Data_DataTable_Refresh.md) | Obsolete.Refreshes this table to be up-to-date with the current settings. This will reload data from the DataSource or recalculate depending on the type of table. |
|   | [RefreshOnDemandData](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData.md) | Refreshes data that depends on other data and is not automatically updated. This includes on-demand data with manual refresh, data functions with update behavior Manual and calculations with update behavior Invalidate. |
|   | [RefreshOnDemandData(Action)](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData_1.md) | Refreshes data that depends on other data and is not automatically updated. This includes on-demand data with manual refresh, data functions with update behavior Manual and calculations with update behavior Invalidate. |
|   | [ReloadAllData](M_Spotfire_Dxp_Data_DataTable_ReloadAllData.md) | Reloads all data in this data table including data sources set to store their data. |
|   | [ReloadLinkedData](M_Spotfire_Dxp_Data_DataTable_ReloadLinkedData.md) | Reloads only linked data in this data table. |
|   | [RemoveRows](M_Spotfire_Dxp_Data_DataTable_RemoveRows.md) | Remove rows from this table. |
|   | [ReplaceData](M_Spotfire_Dxp_Data_DataTable_ReplaceData.md) | Replace the data in the table with the columns in the data source. Use CreateFileDataSource(String) to create a data source from a file path. |
|   | [Select](M_Spotfire_Dxp_Data_DataTable_Select.md) | Returns the rows that matches the where clause expression. The expression must be a boolean Spotfire expression. |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableCrossReferencePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1.md) | Serializes an Undoable*Property with value of type T storing it in info with key property.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_1.md) | Serializes an UndoableList with values of type T storing it in info with key list.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoablePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_2.md) | Serializes an UndoableProperty with value of type T storing it in info with key property.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_3.md) | Serializes an UndoableSet storing it in info with key given by the property name of the set.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyTKey, TValue(SerializationInfo, StreamingContext, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__2.md) | Serializes an UndoableDictionary storing it in info with key given by the property name of the dictionary.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyTKey, TNode(SerializationInfo, StreamingContext, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__2_1.md) | Serializes an UndoableKeyedCollectionTKey, TNode storing it in info with key given by the property name of the keyedCollection.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializeReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeReadOnlyProperty__1.md) | Serializes a read-only property of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [ValidateAttached](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ValidateAttached.md) | Validates that the node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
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
No public constructors are defined for a data table, see the[DataTableCollection](T_Spotfire_Dxp_Data_DataTableCollection.md)class for creation methods.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)