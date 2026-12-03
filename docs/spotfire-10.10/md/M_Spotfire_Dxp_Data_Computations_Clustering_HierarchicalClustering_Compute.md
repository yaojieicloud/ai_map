# HierarchicalClusteringCompute Method

| HierarchicalClusteringCompute Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Computes the Hierarchical clusterings requested in row and column settings.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static HierarchicalClusteringOutput Compute( DataRowReader matrixOfDoublesReader, HierarchicalClusteringSettings rowSettings, HierarchicalClusteringSettings columnSettings, HierarchicalClusteringOptions clusteringOptions )
```

##### Parameters
matrixOfDoublesReaderType:[Spotfire.Dxp.DataDataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)This[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)must provide a matrix of doubles, without any missing values.rowSettingsType:[Spotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringSettings](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings.md)Clustering requested on the rows (null allowed ifcolumnSettingsis not null).columnSettingsType:[Spotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringSettings](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringSettings.md)Clustering requested on the columns (null allowed ifrowSettingsis not null).clusteringOptionsType:[Spotfire.Dxp.Data.Computations.ClusteringHierarchicalClusteringOptions](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOptions.md)Options for thread and memory limits, as a ClusteringOptions object 

            (null is allowed giving the same options asClusteringOptions.Default).
##### Return Value
Type:[HierarchicalClusteringOutput](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOutput.md)A[HierarchicalClusteringOutput](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringOutput.md)object.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[HierarchicalClustering Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClustering.md)[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)