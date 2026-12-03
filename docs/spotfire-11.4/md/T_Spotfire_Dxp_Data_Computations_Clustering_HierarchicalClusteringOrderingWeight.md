# HierarchicalClusteringOrderingWeight Enumeration

| HierarchicalClusteringOrderingWeight Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents weight functions used for computing a sorting so the 
            dendrogram tree can be drawn without crossings.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)