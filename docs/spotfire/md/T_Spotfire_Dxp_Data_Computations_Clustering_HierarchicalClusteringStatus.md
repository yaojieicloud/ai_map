# HierarchicalClusteringStatus Enumeration

| HierarchicalClusteringStatus Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Represents status of a hierarchical clustering run that returns a value.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public enum HierarchicalClusteringStatus
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Success | 0 | The row- and column results are assigned corresponding to the row and column settings. |
|   | ProgressCancel | 1 | Calculation was terminated after progress cancel. |
|   | TooFewRows | -1 | Need at least two rows to compute a row clustering. |
|   | NotEnoughFreeMemory | -3 | The clustering algorithm could not find enough free memory to complete the clustering. |
|   | InfiniteDistance | -4 | The clustering algorithm encountered an infinite float distance in the clustering process. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)