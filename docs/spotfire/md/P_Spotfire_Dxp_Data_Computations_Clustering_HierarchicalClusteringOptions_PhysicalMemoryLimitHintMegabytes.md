# HierarchicalClusteringOptionsPhysicalMemoryLimitHintMegabytes Property

| HierarchicalClusteringOptionsPhysicalMemoryLimitHintMegabytes Property | Spotfire 15.1 API Reference |
| --- | --- |
This is a hint to the clustering algorithm how much physical memory it can use. 

            For large problems different internal algorithms will be selected depending on this value. The fastest algorithm is in most

            cases based on storing the entire distance matrix.
The distance matrix for hierarchical clustering is growing qudratically in the number of elements in the input. Thus for large input data all of the distance matrix will not fit in memory. Given 500 MBytes the algorithm can store the distance matrix up to around 15000 input elements. For larger input, HierarchicalClustering is using caching and recalculation algorithms based on the distance measure and clustering method. These can be slower, but are much faster than a full distance matrix algorithm that is swapping.

Raising the value too high compared to the physical memory in the computer will lead to out of memory exit and/or swapping on large problems. 500 MBytes is a good value on a 2 GByte computer.
Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int PhysicalMemoryLimitHintMegabytes { get; }
```

##### Property Value
Type:Int32
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[HierarchicalClusteringOptions Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOptions.md)[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)