# HierarchicalClusteringOrderingWeight Enumeration

| HierarchicalClusteringOrderingWeight Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Represents weight functions used for computing a sorting so the 
            dendrogram tree can be drawn without crossings.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public enum HierarchicalClusteringOrderingWeight
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | InputAverageRank | 1 | Input rank is the index of the row/column in the input matrix. Lower average for a branch in the tree is sorted before higher average. |
|   | AverageValue | 2 | The average value of all coordinates in the row/column in the input matrix. Lower average for a branch in the tree is sorted before higher average. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)