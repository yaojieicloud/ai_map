# HierarchicalClusteringMethod Enumeration

| HierarchicalClusteringMethod Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents hierachical clustering methods.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)