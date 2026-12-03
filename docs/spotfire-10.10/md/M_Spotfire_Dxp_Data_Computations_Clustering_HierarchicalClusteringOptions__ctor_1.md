# HierarchicalClusteringOptions Constructor (Int32, Int32, Boolean)

| HierarchicalClusteringOptions Constructor (Int32, Int32, Boolean) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Constructs a ClusteringOptions object with given limit on maximum threads allowed and 
            a hint on maximum physical memory that should be used and
            if a subprocess should be used for the computation.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public HierarchicalClusteringOptions( int maximumThreadCount, int physicalMemoryLimitHintMegabytes, bool useSubProcess )
```

##### Parameters
maximumThreadCountType:SystemInt32Maximumn number of threads allowed for the clusterig algorithm, 1 or more.physicalMemoryLimitHintMegabytesType:SystemInt32A limit hint on the number of megabytes physical memory allowed for the
            clustering algorithm.useSubProcessType:SystemBooleanIftrueand a service provider is given
            separate process will be started for the clustering computation.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[HierarchicalClusteringOptions Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOptions.md)HierarchicalClusteringOptions Overload[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)