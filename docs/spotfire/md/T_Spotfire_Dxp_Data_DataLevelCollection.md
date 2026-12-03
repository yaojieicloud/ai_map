# DataLevelCollection Class

| DataLevelCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
A collection of the levels in a[DataHierarchy](T_Spotfire_Dxp_Data_DataHierarchy.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataLevelCollectionNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class DataLevelCollection : IEnumerable<DataLevel>, IEnumerable, ISerializable
```

The DataLevelCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Data_DataLevelCollection_Count.md) | Gets the number of levels in the collection. |
|   | [ItemInt32](P_Spotfire_Dxp_Data_DataLevelCollection_Item.md) | Gets the level at a given index. |
|   | [ItemString](P_Spotfire_Dxp_Data_DataLevelCollection_Item_1.md) | Gets the level with a given name. |
|   | [LeafLevel](P_Spotfire_Dxp_Data_DataLevelCollection_LeafLevel.md) | Gets the leaf (lowest) level of the hierarchy. |
|   | [RootLevel](P_Spotfire_Dxp_Data_DataLevelCollection_RootLevel.md) | Gets the root (highest) level of the hierarchy. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_DataLevelCollection_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataLevelCollection_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_DataLevelCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)