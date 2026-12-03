# UndoableDictionaryTKey, TValue Class

| UndoableDictionaryTKey, TValue Class | Spotfire 15.1 API Reference |
| --- | --- |
A dictionary where all operations are undoable.
## Inheritance Hierarchy

---
SystemObjectNodeUndoableNodeBaseUndoableNodeUndoableCollectionNodeSpotfire.Dxp.Framework.DocumentModelUndoableDictionaryTKey, TValueNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class UndoableDictionary<TKey, TValue> : UndoableCollectionNode, IDictionary<TKey, TValue>, ICollection<KeyValuePair<TKey, TValue>>, IEnumerable<KeyValuePair<TKey, TValue>>, IEnumerable
```

##### Type Parameters
TKeyTValue
The UndoableDictionaryTKey, TValue type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_Count.md) | Gets the number of elements contained in the ICollectionT. |
|   | [IsReadOnly](P_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_IsReadOnly.md) | Gets a value indicating whether the ICollectionT is read-only. |
|   | [Item](P_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_Item.md) | Gets or sets the TValue with the specified key. |
|   | [Keys](P_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_Keys.md) | Gets an ICollectionT containing the keys of the IDictionaryTKey, TValue. |
|   | [Values](P_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_Values.md) | Gets an ICollectionT containing the values in the IDictionaryTKey, TValue. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add(KeyValuePairTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_Add.md) | Adds an item to the ICollectionT. |
|   | [Add(TKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_Add_1.md) | Adds an element with the provided key and value to the IDictionaryTKey, TValue. |
|   | [Clear](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_Clear.md) | Removes all items from the ICollectionT. |
|   | [Contains](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_Contains.md) | Determines whether the ICollectionT contains a specific value. |
|   | [ContainsKey](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_ContainsKey.md) | Determines whether the IDictionaryTKey, TValue contains an element with the specified key. |
|   | [CopyTo](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_CopyTo.md) | Copies the elements of the ICollectionT to an Array, starting at a particular Array index. |
|   | [GetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Remove(KeyValuePairTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_Remove.md) | Removes the first occurrence of a specific object from the ICollectionT. |
|   | [Remove(TKey)](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_Remove_1.md) | Removes the element with the specified key from the IDictionaryTKey, TValue. |
|   | [ReplaceAll](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_ReplaceAll.md) | Replaces the contents of this instance with the elements in the specified collection. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetValue](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_TryGetValue.md) | Tries to get the value associated with the specified key, returning true upon success. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
Top
## Remarks

---
When the dictionary is modified, it will trigger a PropertyChanged event from its 

            owner, using the PropertyName of the dictionary as the source.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)