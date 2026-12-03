# UndoableSetT Class

| UndoableSetT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A set of items where all operations are undoable.
## Inheritance Hierarchy

---
SystemObjectNodeUndoableNodeBaseUndoableNodeUndoableCollectionNodeSpotfire.Dxp.Framework.DocumentModelUndoableSetTNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] public sealed class UndoableSet<T> : UndoableCollectionNode, IEnumerable<T>, IEnumerable, ICollection<T>
```

##### Type Parameters
TThe type of the items in the set. May be a class that derives 

            from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)or any other immutable type such asintorstring.
The UndoableSetT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1_Count.md) | Gets the number of items contained in this set. |
|   | [IsReadOnly](P_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1_IsReadOnly.md) | Gets a value indicating whether this set is read-only. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add](M_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1_Add.md) | Adds the specified item to this set. If the item already exists, nothing happens. |
|   | [Clear](M_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1_Clear.md) | Removes all items from this set. |
|   | [Contains](M_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1_Contains.md) | Determines whether this set contains the specified item. |
|   | [CopyTo](M_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1_CopyTo.md) | Copies the items of this set to the specified Array, starting at the specified index. |
|   | [GetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1_GetEnumerator.md) | Returns an enumerator that iterates through the items in this set. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Remove](M_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1_Remove.md) | Removes the specified item from this set, returning true if this set contained the item. |
|   | [ReplaceAll](M_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1_ReplaceAll.md) | Replaces the contents of this instance with the elements in the specified collection. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through the items in this set. |
Top
## Remarks

---
When the set is modified, its owner will raise an event using the PropertyName that the 

            set was constructed with.

            

            To construct an instance of UndoableSet, use the corresponding CreateProperty() overload in[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)