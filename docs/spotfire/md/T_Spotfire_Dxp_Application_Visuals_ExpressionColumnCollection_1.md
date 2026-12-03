# ExpressionColumnCollectionT Class

| ExpressionColumnCollectionT Class | Spotfire 15.1 API Reference |
| --- | --- |
Collection class for[ExpressionColumn](T_Spotfire_Dxp_Application_Visuals_ExpressionColumn.md)s.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModelDocumentNodeListBase](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md)T[Spotfire.Dxp.Framework.DocumentModelDocumentNodeList](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md)TSpotfire.Dxp.Application.VisualsExpressionColumnCollectionT[Spotfire.Dxp.Application.VisualsParallelCoordinatePlotColumnCollection](T_Spotfire_Dxp_Application_Visuals_ParallelCoordinatePlotColumnCollection.md)Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public abstract class ExpressionColumnCollection<T> : DocumentNodeList<T>, IEnumerable where T : ExpressionColumn
```

##### Type Parameters
T
The ExpressionColumnCollectionT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ExpressionColumnCollectionT](M_Spotfire_Dxp_Application_Visuals_ExpressionColumnCollection_1__ctor.md) | Implements ISerializable. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Count.md) | Gets the number of elements contained in this instance.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Item](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Item.md) | Gets or sets the element at the specified index.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Add.md) | Adds an item to this collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [AddRange](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_AddRange.md) | Adds the elements of the specified collection to the end of this collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [Clear](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Clear.md) | Removes all items from this collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [Contains](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Contains.md) | Determines whether the specified value is in this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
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
|   | [DeclareInternalEventHandlers](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeclareInternalEventHandlers.md) | Override this method to declare handlers of internal events.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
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
|   | [GetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_GetEnumerator.md) | Returns an enumerator that iterates through this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [GetObjectData](M_Spotfire_Dxp_Application_Visuals_ExpressionColumnCollection_1_GetObjectData.md) | Implements ISerializable.(Overrides[DocumentNodeListBaseTGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_GetObjectData.md).) |
|   | [GetPersistedTypeName](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetPersistedTypeName.md) | Can be used in the deserialization constructor to get the type name that the class corresponding to this class had when it was originally serialized. Will return null if the specified caller type has no correspondence in the serialized information(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetPersistedVersion](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetPersistedVersion.md) | Can be used in the deserialization constructor to get the persistence version that this class was marked with when it was originally serialized. Will return null if the specified caller type has no correspondence in the serialized information(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_IndexOf.md) | Searches for the specified value and returns the zero-based index of the first occurrence within this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [Insert](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Insert.md) | Inserts an element into this collection at the specified index.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [InsertRange](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_InsertRange.md) | Inserts the elements of the specified collection at the specified index in this collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [InternalAdd](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalAdd.md) | Adds an item to this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalClear](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalClear.md) | Removes all items from this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalCopyTo](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalCopyTo.md) | Copies the elements to the array starting at the specified arrayIndex.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalInsert](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalInsert.md) | Inserts an element into this collection at the specified index.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalInsertRange](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalInsertRange.md) | InsertRange.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalMove](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalMove.md) | Moves the item at the specified index to a new location in the collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalRemove](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalRemove.md) | Removes the first occurrence of a specific object from this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalRemoveAt](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalRemoveAt.md) | Removes the element at the specified index.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalRemoveRange](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalRemoveRange.md) | RemoveRange.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalReplaceAll](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalReplaceAll.md) | Replaces the contents of the list with the elements in the specified collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalSet](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalSet.md) | Sets the item at the specified index.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalSort](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_InternalSort.md) | Sorts the elements in the collection using the specified ComparisonT delegate.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [InternalTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_InternalTransaction.md) | Starts an internal transaction on the document model by executing the specified executor delegate.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Move](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Move.md) | Moves the item at the specified index to a new location in the collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [OnConfigure](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnConfigure.md) | Allows a node to configure itself to the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [OnConfigured](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnConfigured.md) | Allows a node to configure itself to the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [OnReconfigure](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnReconfigure.md) | Allows a node to reconfigure itself to a new part of the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [OnReconfigured](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnReconfigured.md) | Allows a node to reconfigure itself to a new part of the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Remove](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_Remove.md) | Removes the first occurrence of a specific object from this collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [RemoveAt](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_RemoveAt.md) | Removes the element at the specified index.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [RemoveRange](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_RemoveRange.md) | Removes a range of count elements starting at the specified index.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [ReplaceAll](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1_ReplaceAll.md) | Replaces the contents of the list with the elements in the specified collection.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableCrossReferencePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1.md) | Serializes an Undoable*Property with value of type T storing it in info with key property.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_1.md) | Serializes an UndoableList with values of type T storing it in info with key list.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoablePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_2.md) | Serializes an UndoableProperty with value of type T storing it in info with key property.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_3.md) | Serializes an UndoableSet storing it in info with key given by the property name of the set.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyTKey, TValue(SerializationInfo, StreamingContext, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__2.md) | Serializes an UndoableDictionary storing it in info with key given by the property name of the dictionary.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyTKey, TNode(SerializationInfo, StreamingContext, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__2_1.md) | Serializes an UndoableKeyedCollectionTKey, TNode storing it in info with key given by the property name of the keyedCollection.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializeReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeReadOnlyProperty__1.md) | Serializes a read-only property of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ToArray](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_ToArray.md) | Copies the elements of the collection to a new array.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [ValidateAttached](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ValidateAttached.md) | Validates that the node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | ICollectionTContains | Determines whether the ICollectionT contains a specific value.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | ICollectionTCopyTo | Copies the elements of the ICollectionT to an Array, starting at a particular Array index.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | ICollectionTCount | Gets the number of elements contained in the ICollectionT.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | IListTIndexOf | Determines the index of a specific item in the IListT.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
|   | ICollectionTIsReadOnly | Gets a value indicating whether the ICollectionT is read-only.(Inherited from[DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md).) |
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
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)