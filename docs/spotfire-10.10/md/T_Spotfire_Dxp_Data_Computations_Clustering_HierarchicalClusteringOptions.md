# HierarchicalClusteringOptions Class

| HierarchicalClusteringOptions Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Holds options for the clustering algorithm.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringOptionsNamespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class HierarchicalClusteringOptions
```

The HierarchicalClusteringOptions type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [HierarchicalClusteringOptions(Int32, Int32)](M_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOptions__ctor.md) | Obsolete.Constructs a ClusteringOptions object with given limit on maximum threads allowed and a hint on maximum physical memory that should be used. |
|   | [HierarchicalClusteringOptions(Int32, Int32, Boolean)](M_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOptions__ctor_1.md) | Constructs a ClusteringOptions object with given limit on maximum threads allowed and a hint on maximum physical memory that should be used and if a subprocess should be used for the computation. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [MaximumThreadCount](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOptions_MaximumThreadCount.md) | An upper limit on the number of threads the clustering algorithm will use. By default the algorithm will use the same number of threads that there are cores in the computer. With this parameter it is possible to lower the number of threads used. |
|   | [PhysicalMemoryLimitHintMegabytes](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOptions_PhysicalMemoryLimitHintMegabytes.md) | This is a hint to the clustering algorithm how much physical memory it can use. For large problems different internal algorithms will be selected depending on this value. The fastest algorithm is in most cases based on storing the entire distance matrix. The distance matrix for hierarchical clustering is growing qudratically in the number of elements in the input. Thus for large input data all of the distance matrix will not fit in memory. Given 500 MBytes the algorithm can store the distance matrix up to around 15000 input elements. For larger input, HierarchicalClustering is using caching and recalculation algorithms based on the distance measure and clustering method. These can be slower, but are much faster than a full distance matrix algorithm that is swapping.Raising the value too high compared to the physical memory in the computer will lead to out of memory exit and/or swapping on large problems. 500 MBytes is a good value on a 2 GByte computer. |
|   | [UseSubProcess](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOptions_UseSubProcess.md) | If true a subprocess will be used for the clusterng computation. |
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
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [Default](F_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOptions_Default.md) | Default options, giving a clustering option that does not limit the number of threads, and 500 MBytes hit for the native clustering code. The native code will run in a separate process. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)