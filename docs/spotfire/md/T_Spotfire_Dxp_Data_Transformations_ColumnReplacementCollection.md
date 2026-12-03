# ColumnReplacementCollection Class

| ColumnReplacementCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a collection of columns to replace.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.TransformationsColumnReplacementCollectionNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public sealed class ColumnReplacementCollection : IList<ColumnReplacement>, ICollection<ColumnReplacement>, IEnumerable<ColumnReplacement>, IEnumerable, ISerializable
```

The ColumnReplacementCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_Count.md) | The number of items in the collection. |
|   | [IsReadOnly](P_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_IsReadOnly.md) | Gets a value indicating whether the collection is read-only. |
|   | [Item](P_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_Item.md) | Gets or sets the element at the specified index. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add(String, ColumnSelection)](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_Add.md) | Replace the columns in selection with one created from expression. |
|   | [Add(String, ColumnSelection, IDataFormatter)](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_Add_1.md) | Replace the columns in selection with one created from expression. |
|   | [Add(String, String, ColumnSelection)](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_Add_2.md) | Replace the columns in selection with one created from expression. |
|   | [Add(String, String, ColumnSelection, IDataFormatter)](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_Add_3.md) | Replace the columns in selection with one created from expression. |
|   | [Clear](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_Clear.md) | Clears the collection. |
|   | [Contains](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_Contains.md) | Determines whether the collection contains a specific value. |
|   | [CopyTo](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_CopyTo.md) | Copies the elements of the collection to an Array, starting at a particular Array index. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_IndexOf.md) | Returns the index of the item. |
|   | [Insert](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_Insert.md) | Inserts an item at the specified index. |
|   | [Remove](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_Remove.md) | Removes the first occurrence of a specific object from the collection. |
|   | [RemoveAt](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_RemoveAt.md) | Removes the item at the specified index. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | ICollectionColumnReplacementAdd | Adds an item to the collection. |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)