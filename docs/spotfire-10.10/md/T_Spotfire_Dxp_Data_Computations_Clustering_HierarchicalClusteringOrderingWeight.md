# HierarchicalClusteringOrderingWeight Enumeration

| HierarchicalClusteringOrderingWeight Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents weight functions used for computing a sorting so the 
            dendrogram tree can be drawn without crossings.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)