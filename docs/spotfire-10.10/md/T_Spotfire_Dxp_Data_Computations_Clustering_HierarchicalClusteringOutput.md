# HierarchicalClusteringOutput Class

| HierarchicalClusteringOutput Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Holds the result status of the clustering calculation and 

            the row and column clustering results if these were computed.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringOutputNamespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)