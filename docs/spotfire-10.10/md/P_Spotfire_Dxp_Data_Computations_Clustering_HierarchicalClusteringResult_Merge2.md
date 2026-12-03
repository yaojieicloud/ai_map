# HierarchicalClusteringResultMerge2 Property

| HierarchicalClusteringResultMerge2 Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the second merge column.Merge2[n]holds the index representing the second cluster/leaf to join at level n.Merge1andMerge2hold information about which clusters are joined 

            and in what order they are joined.

            Negative values refer to leaves (1-based indexing of the input), 

            positive values refer to clusters joined at lower level (1-based indexing of merge1 and merge2).
Observe that PageableList indexing is zero-base but the information in Merge1 and Merge2 is 1-based.
Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public PageableList<int> Merge2 { get; }
```

##### Property Value
Type:[PageableList](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)Int32
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[HierarchicalClusteringResult Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringResult.md)[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)