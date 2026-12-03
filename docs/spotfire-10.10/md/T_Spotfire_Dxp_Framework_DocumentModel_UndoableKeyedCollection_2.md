# UndoableKeyedCollectionTKey, TNode Class

| UndoableKeyedCollectionTKey, TNode Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
An undoable collection of document nodes that behaves like a hybrid between a list and a dictionary.
## Inheritance Hierarchy

---
SystemObjectNodeUndoableNodeBaseUndoableNodeUndoableCollectionNodeSpotfire.Dxp.Framework.DocumentModelUndoableKeyedCollectionTKey, TNodeNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] public class UndoableKeyedCollection<TKey, TNode> : UndoableCollectionNode, IList<TNode>, ICollection<TNode>, IEnumerable<TNode>, IEnumerable where TNode : DocumentNode
```

##### Type Parameters
TKeyThe type of key held by the nodes in the collection.TNodeThe type of the nodes in the collection.
The UndoableKeyedCollectionTKey, TNode type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Count.md) | Gets the number of elements contained in the ICollectionT. |
|   | [ItemInt32](P_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Item.md) | Gets or sets the TNode at the specified index. |
|   | [ItemTKey](P_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Item_1.md) | Gets the element with the specified key. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Add.md) | Adds an item to the ICollectionT. |
|   | [AddRange](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_AddRange.md) | Adds the elements of the specified collection to the end of this instance. |
|   | [AsReadOnly](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_AsReadOnly.md) | Returns a read-only IListT containing the elements in this collection. |
|   | [Clear](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Clear.md) | Removes all items from the ICollectionT. |
|   | [Contains](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Contains.md) | Determines whether the ICollectionT contains a specific value. |
|   | [ContainsKey](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_ContainsKey.md) | Determines whether the specified key contains key. |
|   | [CopyTo](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_CopyTo.md) | Copies the elements of the ICollectionT to an Array, starting at a particular Array index. |
|   | [Exists](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Exists.md) | Determines whether the List contains elements that match the conditions defined by the specified predicate. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [Find](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Find.md) | Searches for an element that matches the conditions defined by the specified predicate, and returns the first occurrence within the collection. |
|   | [FindAll](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_FindAll.md) | Retrieves the all the elements that match the conditions defined by the specified predicate. |
|   | [GetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | [GetObjectData](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_GetObjectData.md) | Implements ISerializable.(OverridesUndoableCollectionNode.GetObjectData(SerializationInfo, StreamingContext).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_IndexOf.md) | Determines the index of a specific item in the IListT. |
|   | [Insert](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Insert.md) | Inserts an item to the IListT at the specified index. |
|   | [InsertRange](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_InsertRange.md) | Inserts the elements of the specified collection at the specified index. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Remove(TKey)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Remove.md) | Removes the element with the specified key, returning true if this instance contained an element with the specified key prior to the removal. |
|   | [Remove(TNode)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Remove_1.md) | Removes the first occurrence of a specific object from the ICollectionT. |
|   | [RemoveAll](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_RemoveAll.md) | Removes all elements that match the conditions defined by the specified predicate. |
|   | [RemoveAt](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_RemoveAt.md) | Removes the IListT item at the specified index. |
|   | [RemoveRange](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_RemoveRange.md) | Remove count elements starting at position index. If count is zero, no elements are removed and no event is raised. |
|   | [ReplaceAll](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_ReplaceAll.md) | Replaces the contents of this instance with the elements in the specified collection. |
|   | [Sort](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Sort.md) | Sorts the elements in this collection using the default comparer. |
|   | [Sort(IComparerTNode)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Sort_1.md) | Sorts the elements in this collection using the specified comparer. |
|   | [Sort(ComparisonTNode)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Sort_2.md) | Sorts the elements in this collection using the specified System.Comparison. |
|   | [Sort(Int32, Int32, IComparerTNode)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_Sort_3.md) | Sorts the elements in a range of collection using the specified comparer. |
|   | [ToArray](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_ToArray.md) | Copies the elements of this collection to a new array. |
|   | [ToCollection](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_ToCollection.md) | Copies the elements of the UndoableKeyedCollection to a Collection |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetValue](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_TryGetValue.md) | Tries to get the element associated with the specified key, returning true upon success. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
|   | ICollectionTNodeIsReadOnly | Gets a value indicating whether the ICollectionT is read-only. |
Top
## Remarks

---
An UndoableKeyedCollection is a list of document nodes that can be efficiently accessed both using the 

            index in the list (just like an[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)) and a key. Each node in an UndoableKeyedCollection

            must have an[UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md)with value of typeTKey. The value of 

            that property can be used to efficiently access the nodes.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)