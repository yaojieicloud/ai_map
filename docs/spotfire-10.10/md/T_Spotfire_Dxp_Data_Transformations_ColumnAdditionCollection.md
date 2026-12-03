# ColumnAdditionCollection Class

| ColumnAdditionCollection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a collection of columns to add.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.TransformationsColumnAdditionCollectionNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public sealed class ColumnAdditionCollection : IList<ColumnAddition>, ICollection<ColumnAddition>, IEnumerable<ColumnAddition>, IEnumerable, ISerializable
```

The ColumnAdditionCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_Count.md) | The number of items in the collection. |
|   | [IsReadOnly](P_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_IsReadOnly.md) | Gets a value indicating whether the collection is read-only. |
|   | [Item](P_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_Item.md) | Gets or sets the element at the specified index. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add(String)](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_Add.md) | Adds a column computed from the expression. |
|   | [Add(String, IDataFormatter)](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_Add_1.md) | Adds a column computed from the expression. |
|   | [Add(String, String)](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_Add_2.md) | Adds a column computed from the expression. |
|   | [Add(String, String, IDataFormatter)](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_Add_3.md) | Adds a column computed from the expression. |
|   | [Clear](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_Clear.md) | Clears the collection. |
|   | [Contains](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_Contains.md) | Determines whether the collection contains a specific value. |
|   | [CopyTo](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_CopyTo.md) | Copies the elements of the collection to an Array, starting at a particular Array index. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_IndexOf.md) | Returns the index of the item. |
|   | [Insert](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_Insert.md) | Inserts an item at the specified index. |
|   | [Remove](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_Remove.md) | Removes the first occurrence of a specific object from the collection. |
|   | [RemoveAt](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_RemoveAt.md) | Removes the item at the specified index. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | ICollectionColumnAdditionAdd | Adds an item to the collection. |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)