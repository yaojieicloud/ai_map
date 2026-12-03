# FilterGroup Class

| FilterGroup Class | Spotfire 15.1 API Reference |
| --- | --- |
A container for one or more[FilterHandle](T_Spotfire_Dxp_Application_Filters_FilterHandle.md)s which can

            be placed into a[FilterPanel](T_Spotfire_Dxp_Application_Filters_FilterPanel.md)to group filters. AFilterGroupis uniquely identified by its name within any given panel.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.FiltersFilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md)Spotfire.Dxp.Application.FiltersFilterGroup[Spotfire.Dxp.Application.FiltersFilterSubGroup](T_Spotfire_Dxp_Application_Filters_FilterSubGroup.md)[Spotfire.Dxp.Application.FiltersTableGroup](T_Spotfire_Dxp_Application_Filters_TableGroup.md)Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public abstract class FilterGroup : FilterGroupItem
```

The FilterGroup type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [FilterGroup](M_Spotfire_Dxp_Application_Filters_FilterGroup__ctor.md) | Implements ISerializable. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Expanded](P_Spotfire_Dxp_Application_Filters_FilterGroup_Expanded.md) | Gets a value indicating whether this group is expanded or collapsed. This property defaults to true. |
|   | [FilterHandles](P_Spotfire_Dxp_Application_Filters_FilterGroup_FilterHandles.md) | Gets the filter handles in this group. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsEmpty](P_Spotfire_Dxp_Application_Filters_FilterGroup_IsEmpty.md) | Gets a value indicating whether or not this group is empty. |
|   | [Items](P_Spotfire_Dxp_Application_Filters_FilterGroup_Items.md) | Gets the items. |
|   | [Name](P_Spotfire_Dxp_Application_Filters_FilterGroup_Name.md) | Gets the group display name, that is, its caption. |
|   | [Panel](P_Spotfire_Dxp_Application_Filters_FilterGroup_Panel.md) | Gets the FilterPanel to which this FilterGroup belongs. |
|   | [ParentGroup](P_Spotfire_Dxp_Application_Filters_FilterGroupItem_ParentGroup.md) | Gets the parent group.(Inherited from[FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md).) |
|   | [Selected](P_Spotfire_Dxp_Application_Filters_FilterGroupItem_Selected.md) | Gets a value indicating whether this FilterGroupItem is selected.(Inherited from[FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Visible](P_Spotfire_Dxp_Application_Filters_FilterGroupItem_Visible.md) | Gets or sets a value indicating whether this FilterGroupItem is visible in its FilterGroup.(Inherited from[FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add](M_Spotfire_Dxp_Application_Filters_FilterGroup_Add.md) | Adds the specified Filter to this group, a FilterHandle is created and returned. |
|   | [ClearFilters](M_Spotfire_Dxp_Application_Filters_FilterGroup_ClearFilters.md) | Removes all existing FilterHandle from this group. |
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
|   | [DeclareInternalEventHandlers](M_Spotfire_Dxp_Application_Filters_FilterGroup_DeclareInternalEventHandlers.md) | Override this method to declare handling of internal events.(Overrides[DocumentNodeDeclareInternalEventHandlers(InternalEventManager)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeclareInternalEventHandlers.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableCrossReferencePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1.md) | Deserializes an UndoableCrossReferencePropertyT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_1.md) | Deserializes an UndoableListT with value of type T stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoablePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_2.md) | Deserializes an UndoablePropertyT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_3.md) | Deserializes an UndoableSetT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyTKey, TValue(SerializationInfo, StreamingContext, PropertyName, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__2_1.md) | Deserializes an UndoableDictionaryTKey, TValue stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyTKey, TNode(SerializationInfo, StreamingContext, PropertyName, PropertyName, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__2.md) | Deserializes an UndoableKeyedCollectionTKey, TNode stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializeReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeReadOnlyProperty__1.md) | Deserializes a read-only property of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DuplicateSubtreeT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DuplicateSubtree__1.md) | Returns a copy of the sub tree spanned from this node that has the same outwards non-owning references. The returned copy will be in state New and is intended to be attached to the document immediately.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetFilter](M_Spotfire_Dxp_Application_Filters_FilterGroup_GetFilter.md) | Finds a filter in this group, given its Name. |
|   | [GetObjectData](M_Spotfire_Dxp_Application_Filters_FilterGroup_GetObjectData.md) | Implements ISerializable.(Overrides[FilterGroupItemGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Application_Filters_FilterGroupItem_GetObjectData.md).) |
|   | [GetPersistedTypeName](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetPersistedTypeName.md) | Can be used in the deserialization constructor to get the type name that the class corresponding to this class had when it was originally serialized. Will return null if the specified caller type has no correspondence in the serialized information(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetPersistedVersion](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetPersistedVersion.md) | Can be used in the deserialization constructor to get the persistence version that this class was marked with when it was originally serialized. Will return null if the specified caller type has no correspondence in the serialized information(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetService](M_Spotfire_Dxp_Application_Filters_FilterGroup_GetService.md) | Provide ourselves as a service.(OverridesNode.GetService(Type).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InternalTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_InternalTransaction.md) | Starts an internal transaction on the document model by executing the specified executor delegate.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OnConfigure](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnConfigure.md) | Allows a node to configure itself to the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [OnConfigured](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnConfigured.md) | Allows a node to configure itself to the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [OnReconfigure](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnReconfigure.md) | Allows a node to reconfigure itself to a new part of the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [OnReconfigured](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnReconfigured.md) | Allows a node to reconfigure itself to a new part of the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Remove](M_Spotfire_Dxp_Application_Filters_FilterGroup_Remove.md) | Removes the FilterHandle for the specified Filter from this group. If the filter is not a member of this group, calling this method will not have any effect. |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableCrossReferencePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1.md) | Serializes an Undoable*Property with value of type T storing it in info with key property.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_1.md) | Serializes an UndoableList with values of type T storing it in info with key list.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoablePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_2.md) | Serializes an UndoableProperty with value of type T storing it in info with key property.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_3.md) | Serializes an UndoableSet storing it in info with key given by the property name of the set.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyTKey, TValue(SerializationInfo, StreamingContext, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__2.md) | Serializes an UndoableDictionary storing it in info with key given by the property name of the dictionary.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyTKey, TNode(SerializationInfo, StreamingContext, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__2_1.md) | Serializes an UndoableKeyedCollectionTKey, TNode storing it in info with key given by the property name of the keyedCollection.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializeReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeReadOnlyProperty__1.md) | Serializes a read-only property of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SortMembersAscending](M_Spotfire_Dxp_Application_Filters_FilterGroup_SortMembersAscending.md) | Sorts the members of this group alphabetically ascending, based on the names of the members. |
|   | [SortMembersDescending](M_Spotfire_Dxp_Application_Filters_FilterGroup_SortMembersDescending.md) | Sorts the members of this group alphabetically descending, based on the names of the members. |
|   | [ToString](M_Spotfire_Dxp_Application_Filters_FilterGroup_ToString.md) | Returns a String that represents the current Object.(OverridesObjectToString.) |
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
This class cannot be extended through inheritance.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)