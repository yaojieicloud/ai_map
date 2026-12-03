# HierarchicalClusteringSettings Class

| HierarchicalClusteringSettings Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Holds the settings for a Hierarchical Clustering.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringSettingsNamespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] [ImmutableAttribute] public sealed class HierarchicalClusteringSettings : ISerializable
```

The HierarchicalClusteringSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [HierarchicalClusteringSettings](M_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings__ctor.md) | Constructs a clustering setting that can be used in either row or column clustering. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ClusteringMethod](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings_ClusteringMethod.md) | The ClusteringMethod that the clustering algorithm will use. |
|   | [OrderingWeight](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings_OrderingWeight.md) | The OrderingWeight that the clustering algorithm will use. |
|   | [SimilarityDistanceMeasure](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings_SimilarityDistanceMeasure.md) | The SimilarityDistanceMeasure that the clustering algorithm will use. |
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
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Remarks

---
Row clustering and column clustering use separate settings.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)