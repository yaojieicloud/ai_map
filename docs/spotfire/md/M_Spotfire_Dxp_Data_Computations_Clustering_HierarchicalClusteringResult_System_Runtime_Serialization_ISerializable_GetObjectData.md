# HierarchicalClusteringResultISerializableGetObjectData Method

| HierarchicalClusteringResultISerializableGetObjectData Method | Spotfire 15.1 API Reference |
| --- | --- |
Populates aSerializationInfowith the data 

            needed to serialize the target object.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
void ISerializable.GetObjectData( SerializationInfo info, StreamingContext context )
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoTheSerializationInfoto populate with data.contextType:System.Runtime.SerializationStreamingContextThe destination (seeStreamingContext) 

            for this serialization.
##### Implements
ISerializableGetObjectData(SerializationInfo, StreamingContext)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| SecurityException | The caller does not have the required permission. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[HierarchicalClusteringResult Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringResult.md)[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)