# HierarchicalClusteringSettings Class

| HierarchicalClusteringSettings Class | Spotfire 15.1 API Reference |
| --- | --- |
Holds the settings for a Hierarchical Clustering.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringSettingsNamespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)