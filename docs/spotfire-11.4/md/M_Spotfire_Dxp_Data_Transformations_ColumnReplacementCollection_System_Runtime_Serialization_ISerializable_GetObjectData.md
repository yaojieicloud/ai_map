# ColumnReplacementCollectionISerializableGetObjectData Method

| ColumnReplacementCollectionISerializableGetObjectData Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Populates aSerializationInfowith the data needed to serialize the target object.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
void ISerializable.GetObjectData( SerializationInfo info, StreamingContext context )
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoTheSerializationInfoto populate with data.contextType:System.Runtime.SerializationStreamingContextThe destination (seeStreamingContext) for this serialization.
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnReplacementCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)