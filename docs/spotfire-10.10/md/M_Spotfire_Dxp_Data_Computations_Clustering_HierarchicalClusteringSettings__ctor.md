# HierarchicalClusteringSettings Constructor

| HierarchicalClusteringSettings Constructor | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Constructs a clustering setting that can be used in either row or column clustering.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public HierarchicalClusteringSettings( HierarchicalClusteringSimilarityDistanceMeasure similarityDistanceMeasure, HierarchicalClusteringMethod clusteringMethod, HierarchicalClusteringOrderingWeight orderingWeight )
```

##### Parameters
similarityDistanceMeasureType:[Spotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringSimilarityDistanceMeasure](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSimilarityDistanceMeasure.md)A[SimilarityDistanceMeasure](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings_SimilarityDistanceMeasure.md)clusteringMethodType:[Spotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringMethod](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringMethod.md)A[ClusteringMethod](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings_ClusteringMethod.md)orderingWeightType:[Spotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringOrderingWeight](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOrderingWeight.md)A[OrderingWeight](P_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings_OrderingWeight.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | IfclusteringMethodis equal toClusteringMethod.WardsMethodthensimilarityDistanceMeasuremust be equal toSimilarityDistanceMeasure.HalfSquareEuclideanDistance. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[HierarchicalClusteringSettings Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings.md)[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)