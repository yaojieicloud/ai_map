# HierarchicalClusteringCompute Method

| HierarchicalClusteringCompute Method | Spotfire 15.1 API Reference |
| --- | --- |
Computes the Hierarchical clustering requested in row and column settings.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[HierarchicalClustering Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClustering.md)[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)