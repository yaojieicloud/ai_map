# HierarchicalClusteringResultISerializableGetObjectData Method

| HierarchicalClusteringResultISerializableGetObjectData Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Populates aSerializationInfowith the data 

            needed to serialize the target object.Namespace:[Spotfire.Dxp.Data.Computations.Clustering](N_Spotfire_Dxp_Data_Computations_Clustering.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[HierarchicalClusteringResult Class](T_Spotfire_Dxp_Data_Computations_Clustering_HierarchicalClusteringResult.md)[Spotfire.Dxp.Data.Computations.Clustering Namespace](N_Spotfire_Dxp_Data_Computations_Clustering.md)