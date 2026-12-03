# HierarchicalClusteringOutput Class

| HierarchicalClusteringOutput Class | Spotfire 15.1 API Reference |
| --- | --- |
Holds the result status of the clustering calculation and 

            the row and column clustering results if these were computed.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringOutputNamespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ImmutableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class HierarchicalClusteringOutput : ISerializable
```

The HierarchicalClusteringOutput type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnResult](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOutput_ColumnResult.md) | Holds the column clustering result as HierarchicalClusteringResult. |
|   | [RowResult](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOutput_RowResult.md) | Holds the row clustering result as HierarchicalClusteringResult. |
|   | [Status](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOutput_Status.md) | Holds the HierarchicalClusteringStatus. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOutput_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)