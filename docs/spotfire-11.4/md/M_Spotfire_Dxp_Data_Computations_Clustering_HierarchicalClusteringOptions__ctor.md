# HierarchicalClusteringOptions Constructor (Int32, Int32)

| HierarchicalClusteringOptions Constructor (Int32, Int32) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Constructs a ClusteringOptions object with given limit on maximum threads allowed and a hint on maximum
            physical memory that should be used.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use: HierarchicalClusteringOptions(int maximumThreadCount, int physicalMemoryLimitHintMegabytes, bool useSubProcess, IServiceProvider serviceProvider) to run Hierarchical clustering in a subprocess.")] public HierarchicalClusteringOptions( int maximumThreadCount, int physicalMemoryLimitHintMegabytes )
```

##### Parameters
maximumThreadCountType:SystemInt32Maximumn number of threads allowed for the clusterig algorithm, 1 or more.physicalMemoryLimitHintMegabytesType:SystemInt32A limit hint on the number of megabytes physical memory allowed for the
            clustering algorithm.
## Remarks

---
Using this constructor gives a clustering option that does not start the clustering in a sub-process.
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[HierarchicalClusteringOptions Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOptions.md)HierarchicalClusteringOptions Overload[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)