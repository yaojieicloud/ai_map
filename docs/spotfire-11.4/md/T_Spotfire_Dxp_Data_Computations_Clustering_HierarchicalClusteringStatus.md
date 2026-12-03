# HierarchicalClusteringStatus Enumeration

| HierarchicalClusteringStatus Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents status of a hierarchical clustering run that returns a value.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)