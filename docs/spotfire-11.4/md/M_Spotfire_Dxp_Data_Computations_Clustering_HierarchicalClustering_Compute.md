# HierarchicalClusteringCompute Method

| HierarchicalClusteringCompute Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Computes the Hierarchical clustering requested in row and column settings.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[HierarchicalClustering Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClustering.md)[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)