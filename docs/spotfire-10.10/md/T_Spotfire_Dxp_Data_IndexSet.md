# IndexSet Class

| IndexSet Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A bitset-like class that represents a collection of indices,

            typically a subset of the rows in a[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)or similar.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataIndexSetNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class IndexSet : IEnumerable<int>, IEnumerable, ISerializable
```

The IndexSet type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [IndexSet](M_Spotfire_Dxp_Data_IndexSet__ctor.md) | Creates an empty IndexSet. |
|   | [IndexSet(IndexSet)](M_Spotfire_Dxp_Data_IndexSet__ctor_1.md) | Creates an IndexSet as a copy of another IndexSet. |
|   | [IndexSet(Int32, Boolean)](M_Spotfire_Dxp_Data_IndexSet__ctor_2.md) | Creates an IndexSet with the specified capacity. |
|   | [IndexSet(Int32, IEnumerableInt32)](M_Spotfire_Dxp_Data_IndexSet__ctor_3.md) | Creates an IndexSet with specified capacity and initial content. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Capacity](P_Spotfire_Dxp_Data_IndexSet_Capacity.md) | Controls the total number of indexes that the IndexSet can hold (numbered Copy0AddLanguageTabSet("ID0EADA0CB0EDA"); to CopyCapacity-1AddLanguageTabSet("ID0EABA0CB0EDA");) Setting capacity will clear the IndexSet. |
|   | [Count](P_Spotfire_Dxp_Data_IndexSet_Count.md) | Number of indexes currently in the set. |
|   | [First](P_Spotfire_Dxp_Data_IndexSet_First.md) | Gets the first index in the IndexSet. |
|   | [IsEmpty](P_Spotfire_Dxp_Data_IndexSet_IsEmpty.md) | True if the set has no indexes (Count == 0). |
|   | [IsFull](P_Spotfire_Dxp_Data_IndexSet_IsFull.md) | True if the all indexes are in the set (Count == Capacity). |
|   | [IsReadOnly](P_Spotfire_Dxp_Data_IndexSet_IsReadOnly.md) | Tells if this IndexSet is read-only. |
|   | [Item](P_Spotfire_Dxp_Data_IndexSet_Item.md) | Indexer. Returns a bool indicating if the index is a member of the set. |
|   | [Last](P_Spotfire_Dxp_Data_IndexSet_Last.md) | Gets the last index in the IndexSet. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddIndex](M_Spotfire_Dxp_Data_IndexSet_AddIndex.md) | Adds the index to the set. If the index is already in the set, nothing is changed. |
|   | [AddIndexes(IEnumerableInt32)](M_Spotfire_Dxp_Data_IndexSet_AddIndexes.md) | Adds the specified indexes to the set. |
|   | [AddIndexes(Int32, Int32)](M_Spotfire_Dxp_Data_IndexSet_AddIndexes_1.md) | Adds a range of indexes to the set. |
|   | [And(IndexSet)](M_Spotfire_Dxp_Data_IndexSet_And.md) | Performs a logical AND between this and that IndexSet. Note: the method changes the internal state of this IndexSet |
|   | [And(IndexSet, IndexSet)](M_Spotfire_Dxp_Data_IndexSet_And_1.md) | Returns a new IndexSet that is a logical AND between two IndexSet. |
|   | [AsReadOnly](M_Spotfire_Dxp_Data_IndexSet_AsReadOnly.md) | Returns this if read-only, otherwise a read-only clone. |
|   | [Assign(IndexSet)](M_Spotfire_Dxp_Data_IndexSet_Assign.md) | Copies the content of the specified IndexSet into this one. |
|   | [Assign(Int32, UInt32)](M_Spotfire_Dxp_Data_IndexSet_Assign_1.md) | Assigns the indexes from the specified array of indexes encoded as bits. The length of the bits array must be Copy(capacity + 31)/32AddLanguageTabSet("ID0EABAE0FB0EDA");. Bits outside of capacity in the last array element are ignored. |
|   | [AssignComplement](M_Spotfire_Dxp_Data_IndexSet_AssignComplement.md) | Copies the complement of the specified IndexSet into this one. In other words, this IndexSet will contain the indexes NOT in that IndexSet. |
|   | [AsWritable](M_Spotfire_Dxp_Data_IndexSet_AsWritable.md) | Returns a clone if this is read-only, otherwise this. |
|   | [Clear](M_Spotfire_Dxp_Data_IndexSet_Clear.md) | Removes all indexes from the set. |
|   | [Clone](M_Spotfire_Dxp_Data_IndexSet_Clone.md) | Creates a writable copy of this IndexSet. |
|   | [Contains](M_Spotfire_Dxp_Data_IndexSet_Contains.md) | Determines whether this IndexSet contains all indexes of that IndexSet. |
|   | [CopyTo](M_Spotfire_Dxp_Data_IndexSet_CopyTo.md) | Copies the indexes in the set to the array starting at the offset. |
|   | [DeleteIndexPositions](M_Spotfire_Dxp_Data_IndexSet_DeleteIndexPositions.md) | Deletes a range of index positions. Existing indexes from CopystartIndex+countAddLanguageTabSet("ID0EABA3EDA"); and above are moved down. |
|   | [Equals(Object)](M_Spotfire_Dxp_Data_IndexSet_Equals_1.md) | Tests that object is an IndexSet and is equal to this one.(OverridesObjectEquals(Object).) |
|   | [Equals(IndexSet)](M_Spotfire_Dxp_Data_IndexSet_Equals.md) | Tests if this IndexSet and that IndexSet have the same Capacity and contain exactly the same indexes. |
|   | [Fill](M_Spotfire_Dxp_Data_IndexSet_Fill.md) | Adds all indexes (as defined by Capacity) to the set. |
|   | [GetBits](M_Spotfire_Dxp_Data_IndexSet_GetBits.md) | Fills the specified array with the indexes encoded as bits. The length of the bits array must be Copy(Capacity + 31)/32AddLanguageTabSet("ID0EABAYEDA");. |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_IndexSet_GetEnumerator.md) | Returns an enumerator for the IndexSet. |
|   | [GetHashCode](M_Spotfire_Dxp_Data_IndexSet_GetHashCode.md) | Returns a hash code for the current state of the IndexSet.(OverridesObjectGetHashCode.) |
|   | [GetNextIndex](M_Spotfire_Dxp_Data_IndexSet_GetNextIndex.md) | Gets the index after the specified one. |
|   | [GetObjectData](M_Spotfire_Dxp_Data_IndexSet_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
|   | [GetPreviousIndex](M_Spotfire_Dxp_Data_IndexSet_GetPreviousIndex.md) | Gets the index before the specified one. |
|   | [GetSubsetCount](M_Spotfire_Dxp_Data_IndexSet_GetSubsetCount.md) | Gets the number of indexes in a subset defined by the startIndex and endIndex arguments. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasIndex](M_Spotfire_Dxp_Data_IndexSet_HasIndex.md) | Returns a bool indicating if the index is a member of the set. |
|   | [InsertIndexPositions](M_Spotfire_Dxp_Data_IndexSet_InsertIndexPositions.md) | Makes room for more indexes. Existing indexes from startIndex and above are moved up. |
|   | [Intersects](M_Spotfire_Dxp_Data_IndexSet_Intersects.md) | Determines whether this and that IndexSet have any indexes in common. |
|   | [Not](M_Spotfire_Dxp_Data_IndexSet_Not.md) | Inverts the set. Any index that was included in the set will be excluded and vice versa. Note: the method changes the internal state of this IndexSet |
|   | [Not(IndexSet)](M_Spotfire_Dxp_Data_IndexSet_Not_1.md) | Returns a new IndexSet that is the complement of the specified source set. Any index that is included in the source set will be excluded and vice versa. |
|   | [NthSmallestIndex](M_Spotfire_Dxp_Data_IndexSet_NthSmallestIndex.md) | Gets the Nth smallest index. Caution: This method is slow (linear time), so you must ensure that your algorithm (or the one using your algorithm) never calls this method many times, which could result in quadratic time. |
|   | [Or(IndexSet)](M_Spotfire_Dxp_Data_IndexSet_Or.md) | Performs a logical OR between this and that IndexSet. Note: the method changes the internal state of this IndexSet |
|   | [Or(IndexSet, IndexSet)](M_Spotfire_Dxp_Data_IndexSet_Or_1.md) | Returns a new IndexSet that is a logical OR between two IndexSet. |
|   | [RemoveIndex](M_Spotfire_Dxp_Data_IndexSet_RemoveIndex.md) | Removes the index from the set. If the index is not in the set, nothing is changed. |
|   | [RemoveIndexes(IEnumerableInt32)](M_Spotfire_Dxp_Data_IndexSet_RemoveIndexes.md) | Removes the specified indexes from the set. |
|   | [RemoveIndexes(Int32, Int32)](M_Spotfire_Dxp_Data_IndexSet_RemoveIndexes_1.md) | Removes a range of indexes from the set. |
|   | [SetReadOnly](M_Spotfire_Dxp_Data_IndexSet_SetReadOnly.md) | Sets this IndexSet to read-only. |
|   | [Subtract(IndexSet)](M_Spotfire_Dxp_Data_IndexSet_Subtract.md) | Subtracts that IndexSet from this one. In other words, the indexes in that IndexSet are removed from this. Note: the method changes the internal state of this IndexSet |
|   | [Subtract(IndexSet, IndexSet)](M_Spotfire_Dxp_Data_IndexSet_Subtract_1.md) | Returns a new IndexSet that is a subtraction between two IndexSet. In other words, the new IndexSet is a copy of set1 without the indexes in set2. |
|   | [ToString](M_Spotfire_Dxp_Data_IndexSet_ToString.md) | Returns a string representation of the IndexSet. Each index position is represented by a 0 or 1, where 1 indicates that the index is in the set.(OverridesObjectToString.) |
|   | [Xor(IndexSet)](M_Spotfire_Dxp_Data_IndexSet_Xor.md) | Performs a logical XOR between this and that IndexSet. Note: the method changes the internal state of this IndexSet |
|   | [Xor(IndexSet, IndexSet)](M_Spotfire_Dxp_Data_IndexSet_Xor_1.md) | Returns a new IndexSet that is a logical XOR between two IndexSet. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_IndexSet_System_Collections_IEnumerable_GetEnumerator.md) | IEnumerable.GetEnumerator implementation. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)