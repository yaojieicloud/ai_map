# HierarchicalClusteringSettings Constructor

| HierarchicalClusteringSettings Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Constructs a clustering setting that can be used in either row or column clustering.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[HierarchicalClusteringSettings Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings.md)[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)