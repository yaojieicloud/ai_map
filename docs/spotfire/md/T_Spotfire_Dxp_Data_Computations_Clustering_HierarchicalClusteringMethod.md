# HierarchicalClusteringMethod Enumeration

| HierarchicalClusteringMethod Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Represents hierachical clustering methods.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public enum HierarchicalClusteringMethod
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | UPGMA | 1 | Average linkage, UPGMA. |
|   | WPGMA | 2 | Weighted Average Linkage, WPGMA, McQuitty-clustering. |
|   | WardsMethod | 3 | Ward’s method (distance must be half squared Euclidiean distance). |
|   | SingleLinkage | 4 | Single linkage, minimum distance (most similar) linkage. |
|   | CompleteLinkage | 5 | Complete linkage, maximum distance (least similar) linkage. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)