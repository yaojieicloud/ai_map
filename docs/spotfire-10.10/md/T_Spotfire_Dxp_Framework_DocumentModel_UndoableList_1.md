# UndoableListT Class

| UndoableListT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A list of T where all operations on the list are undoable.
## Inheritance Hierarchy

---
SystemObjectNodeUndoableNodeBaseUndoableNodeUndoableCollectionNodeSpotfire.Dxp.Framework.DocumentModelUndoableListTNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] public sealed class UndoableList<T> : UndoableCollectionNode, IList<T>, ICollection<T>, IEnumerable<T>, IEnumerable
```

##### Type Parameters
T
The UndoableListT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Count.md) | Gets the number of elements contained in the ICollectionT. |
|   | [Item](P_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Item.md) | Gets or sets the T at the specified index. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Add.md) | Adds an item to the ICollectionT. |
|   | [AddRange](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_AddRange.md) | Adds the elements of the specified collection to the end of this UndoableListT. |
|   | [AsReadOnly](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_AsReadOnly.md) | Returns a read-only IListT collection containing the elements of this UndoableListT. |
|   | [Clear](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Clear.md) | Removes all items from the ICollectionT. |
|   | [Contains](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Contains.md) | Determines whether the ICollectionT contains a specific value. |
|   | [CopyTo](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_CopyTo.md) | Copies the elements of the ICollectionT to an Array, starting at a particular Array index. |
|   | [Exists](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Exists.md) | Determines whether the List contains elements that match the conditions defined by the specified predicate. |
|   | [Find](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Find.md) | Searches for an element that matches the conditions defined by the specified predicate, and returns the first occurrence within the entire List. |
|   | [FindAll](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_FindAll.md) | Retrieves all the elements that match the conditions defined by the specified predicate. |
|   | [GetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_IndexOf.md) | Determines the index of a specific item in the IListT. |
|   | [Insert](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Insert.md) | Inserts an item to the IListT at the specified index. |
|   | [InsertRange](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_InsertRange.md) | Inserts the elements of the specified collection at the specified index in this UndoableListT. |
|   | [Remove](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Remove.md) | Removes the first occurrence of a specific object from the ICollectionT. |
|   | [RemoveAll](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_RemoveAll.md) | Removes the all the elements that match the conditions defined by the specified predicate. |
|   | [RemoveAt](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_RemoveAt.md) | Removes the IListT item at the specified index. |
|   | [RemoveRange](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_RemoveRange.md) | Remove count elements starting at position index. If count is zero, no elements are removed and no event is raised. |
|   | [ReplaceAll](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_ReplaceAll.md) | Replaces the contents of this list with the elements in the specified collection. |
|   | [Sort](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Sort.md) | Sorts the elements in this UndoableListT using the default comparer. |
|   | [Sort(IComparerT)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Sort_1.md) | Sorts the elements in this UndoableListT using the specified comparer. |
|   | [Sort(ComparisonT)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Sort_2.md) | Sorts the elements in this UndoableListT using the specified System.Comparison. |
|   | [Sort(Int32, Int32, IComparerT)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_Sort_3.md) | Sorts the elements in a range of this UndoableListT using the specified comparer. |
|   | [ToArray](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_ToArray.md) | Copies the elements of the list to a new array. |
|   | [ToCollection](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_ToCollection.md) | Returns a new Collection containing the elements of this UndoableListT. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
|   | ICollectionTIsReadOnly | Gets a value indicating whether the ICollectionT is read-only. |
Top
## Remarks

---
When the list is modified, it will raise a PropertyChanged event from its 

            owner, using the Name property of the list as argument to the event.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)