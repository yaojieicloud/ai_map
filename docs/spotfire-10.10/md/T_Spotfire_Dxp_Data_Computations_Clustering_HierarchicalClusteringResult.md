# HierarchicalClusteringResult Class

| HierarchicalClusteringResult Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
ClusteringResult holds information how leaves and clusters are joined and on what height they are joined. 

            The class also contains an index order how to sort the leaves to draw a dendrogram without crosssing.

            (The clustering information is in a format similar to the clustering result from hclust function in S-PLUS.)
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringResultNamespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ImmutableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class HierarchicalClusteringResult : ISerializable
```

The HierarchicalClusteringResult type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Height](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringResult_Height.md) | Gets the similarity/distance of the clusters joined in Merge1 and Merge2. |
|   | [Merge1](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringResult_Merge1.md) | Gets the first merge column. Merge1[n] holds the index representing the first cluster/leaf to join at level n. Merge1 and Merge2 hold information about which clusters are joined and in what order they are joined. Negative values refer to leaves (1-based indexing of the input), positive values refer to clusters joined at lower level (1-based indexing of merge1 and merge2). Observe that PageableList indexing is zero-base but the information in Merge1 and Merge2 is 1-based. |
|   | [Merge2](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringResult_Merge2.md) | Gets the second merge column. Merge2[n] holds the index representing the second cluster/leaf to join at level n. Merge1 and Merge2 hold information about which clusters are joined and in what order they are joined. Negative values refer to leaves (1-based indexing of the input), positive values refer to clusters joined at lower level (1-based indexing of merge1 and merge2). Observe that PageableList indexing is zero-base but the information in Merge1 and Merge2 is 1-based. |
|   | [Order](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringResult_Order.md) | Gets an index (1-based) ordering of the input so the dendrogram can be drawn without crossings. Observe that PageableList indexing is zero-base but the information in order is 1-based. |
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
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringResult_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)