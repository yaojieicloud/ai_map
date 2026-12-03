# PageableListT Class

| PageableListT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a list that is divided into smaller blocks which are part of the TIBCO Spotfire paging mechanism.It is primarily intended to be used for storing a large number of values.Best performance is achieved by only adding values to the end of the list. 

            Inserting and removing elements is permitted but expensive from a performance perspective.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.CollectionsPageableListTNamespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public sealed class PageableList<T> : IList, ICollection, IEnumerable, IList<T>, ICollection<T>, IEnumerable<T>, IDisposable, ISerializable
```

##### Type Parameters
TThe type for the values in the list.
The following types are currently supported: boolintlongdecimalfloatdoublestringDateTimeTimeSpanBinaryLargeObject

The PageableListT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [PageableListT](M_Spotfire_Dxp_Data_Collections_PageableList_1__ctor.md) | Obsolete.Initializes a new instance of the PageableListT class that is empty. |
|   | [PageableListT(IEnumerableT)](M_Spotfire_Dxp_Data_Collections_PageableList_1__ctor_3.md) | Obsolete.Initializes a new instance of the PageableListT class that contains elements copied from the specified collection. |
|   | [PageableListT(PageableListSettings)](M_Spotfire_Dxp_Data_Collections_PageableList_1__ctor_1.md) | Initializes a new instance of the PageableListT class that is empty. |
|   | [PageableListT(PageableListSettings, IEnumerableT)](M_Spotfire_Dxp_Data_Collections_PageableList_1__ctor_2.md) | Initializes a new instance of the PageableListT class that contains elements copied from the specified collection. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Data_Collections_PageableList_1_Count.md) | Gets the number of elements actually contained in the PageableListT. |
|   | [IsFixedSize](P_Spotfire_Dxp_Data_Collections_PageableList_1_IsFixedSize.md) | Gets a value indicating whether the PageableListT has a fixed size. |
|   | [IsReadOnly](P_Spotfire_Dxp_Data_Collections_PageableList_1_IsReadOnly.md) | Gets a value indicating whether the PageableListT is read-only. |
|   | [IsSynchronized](P_Spotfire_Dxp_Data_Collections_PageableList_1_IsSynchronized.md) | Gets a value indicating whether access to the PageableListT is synchronized (thread safe). |
|   | [Item](P_Spotfire_Dxp_Data_Collections_PageableList_1_Item.md) | Gets or sets the element at the specified index. |
|   | [SyncRoot](P_Spotfire_Dxp_Data_Collections_PageableList_1_SyncRoot.md) | Gets an object that can be used to synchronize access to the PageableListT |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add(Object)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Add.md) | Adds an object to the end of the PageableListT. |
|   | [Add(T)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Add_1.md) | Adds an object to the end of the PageableListT. |
|   | [AsReadOnly](M_Spotfire_Dxp_Data_Collections_PageableList_1_AsReadOnly.md) | Returns this if read-only, otherwise a read-only clone. |
|   | [AsWritable](M_Spotfire_Dxp_Data_Collections_PageableList_1_AsWritable.md) | Returns a writable clone if this is read-only, otherwise this. |
|   | [Clear](M_Spotfire_Dxp_Data_Collections_PageableList_1_Clear.md) | Removes all elements from the PageableListT. |
|   | [Contains(Object)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Contains.md) | Determines whether an element is in the PageableListT. |
|   | [Contains(T)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Contains_1.md) | Determines whether an element is in the PageableListT. |
|   | [CopyTo(Array, Int32)](M_Spotfire_Dxp_Data_Collections_PageableList_1_CopyTo.md) | Copies the entire PageableListT to a compatible one-dimensional array, starting at the specified index of the target array. |
|   | [CopyTo(T, Int32)](M_Spotfire_Dxp_Data_Collections_PageableList_1_CopyTo_1.md) | Copies the entire PageableListT to a compatible one-dimensional array, starting at the specified index of the target array. |
|   | [Dispose](M_Spotfire_Dxp_Data_Collections_PageableList_1_Dispose.md) | Releases all memory associated with the PageableListT. |
|   | [Enumerate](M_Spotfire_Dxp_Data_Collections_PageableList_1_Enumerate.md) | Returns an enumerator that iterate through the given elements. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_Collections_PageableList_1_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf(Object)](M_Spotfire_Dxp_Data_Collections_PageableList_1_IndexOf.md) | Searches for the specified object and returns the zero-based index of the first occurrence within the entire PageableListT. |
|   | [IndexOf(T)](M_Spotfire_Dxp_Data_Collections_PageableList_1_IndexOf_1.md) | Searches for the specified object and returns the zero-based index of the first occurrence within the entire PageableListT. |
|   | [Insert(Int32, Object)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Insert.md) | Inserts an element into the PageableListT at the specified index. |
|   | [Insert(Int32, T)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Insert_1.md) | Inserts an element into the PageableListT at the specified index. |
|   | [Remove(Object)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Remove.md) | Removes the first occurrence of a specific object from the PageableListT. |
|   | [Remove(T)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Remove_1.md) | Removes the first occurrence of a specific object from the PageableListT. |
|   | [RemoveAt](M_Spotfire_Dxp_Data_Collections_PageableList_1_RemoveAt.md) | Removes the element at the specified index of the PageableListT. |
|   | [SetReadOnly](M_Spotfire_Dxp_Data_Collections_PageableList_1_SetReadOnly.md) | Calling this method will turn the list into a read-only collection. Any attempt to change the content after this call will throw an exception. |
|   | [Sort](M_Spotfire_Dxp_Data_Collections_PageableList_1_Sort.md) | Sorts the elements in the entire PageableListT using the default comparer. |
|   | [Sort(IComparerT)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Sort_1.md) | Sorts the elements in the entire PageableListT using the specified comparer. |
|   | [SortS(PageableListS)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Sort__1.md) | Sorts a pair of PageableListT objects (this contains the keys and valueList contains the corresponding items) based on the keys in this. The default comparer is used when sorting. |
|   | [SortS(PageableListS, IComparerT)](M_Spotfire_Dxp_Data_Collections_PageableList_1_Sort__1_1.md) | Sorts a pair of PageableListT objects (this contains the keys and valueList contains the corresponding items) based on the keys in this. The supplied comparer is used when sorting. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_Collections_PageableList_1_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_Collections_PageableList_1_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
|   | [IListItem](P_Spotfire_Dxp_Data_Collections_PageableList_1_System_Collections_IList_Item.md) | Gets or sets the element at the specified index. |
|   | [IListRemoveAt](M_Spotfire_Dxp_Data_Collections_PageableList_1_System_Collections_IList_RemoveAt.md) | Removes the IList item at the specified index. |
Top
## Remarks

---
APageableListTis not thread safe for concurrent reading and writing, but if it

            is made read-only through a call to[SetReadOnly](M_Spotfire_Dxp_Data_Collections_PageableList_1_SetReadOnly.md)multiple readers are handled in a thread safe manner.In read-write mode synchronization needs to be implemented by the caller.
From TIBCO Spotfire 2.2.0 the type parameter <T> may also be BinaryLargeObject, the Spotfire type used to represent a byte stream. From TIBCO Spotfire 3.1.0 the following type parameters are added: bool, long, float and TimeSpan.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)