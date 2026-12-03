# HierarchicalClusteringOptions Constructor (Int32, Int32)

| HierarchicalClusteringOptions Constructor (Int32, Int32) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Constructs a ClusteringOptions object with given limit on maximum threads allowed and a hint on maximum
            physical memory that should be used.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[HierarchicalClusteringOptions Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOptions.md)HierarchicalClusteringOptions Overload[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)