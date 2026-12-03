# HierarchicalClusteringResultMerge2 Property

| HierarchicalClusteringResultMerge2 Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the second merge column.Merge2[n]holds the index representing the second cluster/leaf to join at level n.Merge1andMerge2hold information about which clusters are joined 

            and in what order they are joined.

            Negative values refer to leaves (1-based indexing of the input), 

            positive values refer to clusters joined at lower level (1-based indexing of merge1 and merge2).
Observe that PageableList indexing is zero-base but the information in Merge1 and Merge2 is 1-based.
Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[HierarchicalClusteringResult Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringResult.md)[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)