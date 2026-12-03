# DataNodeCollection Class

| DataNodeCollection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A collection of nodes in a hierarchy level.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataNodeCollectionNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public abstract class DataNodeCollection : IEnumerable<DataNode>, IEnumerable, ISerializable
```

The DataNodeCollection type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataNodeCollection](M_Spotfire_Dxp_Data_DataNodeCollection__ctor.md) | Initializes a new instance of the DataNodeCollection class. Implements ISerializable. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Data_DataNodeCollection_Count.md) | Gets the number of nodes in the collection. |
|   | [IndexMap](P_Spotfire_Dxp_Data_DataNodeCollection_IndexMap.md) | Gets the mapping between the rows in the column/table and the nodes in the hierarchy level. |
|   | [Item](P_Spotfire_Dxp_Data_DataNodeCollection_Item.md) | Gets the node at the given index. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetChildren(IEnumerableInt32)](M_Spotfire_Dxp_Data_DataNodeCollection_GetChildren.md) | Get the child nodes given an enumeration of node indexes. |
|   | [GetChildren(Int32)](M_Spotfire_Dxp_Data_DataNodeCollection_GetChildren_1.md) | Get the child nodes given a node index. |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_DataNodeCollection_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | [GetEnumerator(IDataNodeProducer)](M_Spotfire_Dxp_Data_DataNodeCollection_GetEnumerator_1.md) | Get an enumerator of the nodes in the collection. |
|   | [GetEnumerator(IEnumerableInt32, IDataNodeProducer)](M_Spotfire_Dxp_Data_DataNodeCollection_GetEnumerator_2.md) | Get an enumerator of a subset of the nodes in the collection. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataNodeCollection_GetObjectData.md) | Implements ISerializable. |
|   | [GetParents(IEnumerableInt32)](M_Spotfire_Dxp_Data_DataNodeCollection_GetParents.md) | Get the parent nodes given an enumeration of node indexes. |
|   | [GetParents(Int32)](M_Spotfire_Dxp_Data_DataNodeCollection_GetParents_1.md) | Get the parent nodes given a node index. |
|   | [GetSiblings](M_Spotfire_Dxp_Data_DataNodeCollection_GetSiblings.md) | Get the siblings given a node index. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Data_DataNodeCollection_IndexOf.md) | Get the index of the node that has the given value. |
|   | [Intersect](M_Spotfire_Dxp_Data_DataNodeCollection_Intersect.md) | Get the intersection of the node collections. The nodes must be defined on the same hierarchy level. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Subset](M_Spotfire_Dxp_Data_DataNodeCollection_Subset.md) | Get a subset of the nodes in the collection. |
|   | [Subtract](M_Spotfire_Dxp_Data_DataNodeCollection_Subtract.md) | Create a new node collection where the nodes in the argument collection are removed from this collection. The nodes must be defined on the same hierarchy level. |
|   | [Toggle](M_Spotfire_Dxp_Data_DataNodeCollection_Toggle.md) | Toggle the nodes (xor) between the two collections. The nodes must be defined on the same hierarchy level. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [Union](M_Spotfire_Dxp_Data_DataNodeCollection_Union.md) | Get the union of the node collections. The nodes must be defined on the same hierarchy level. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_DataNodeCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)