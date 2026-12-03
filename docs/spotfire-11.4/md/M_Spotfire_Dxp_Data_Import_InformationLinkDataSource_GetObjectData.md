# InformationLinkDataSourceGetObjectData Method

| InformationLinkDataSourceGetObjectData Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Populates aSerializationInfowith the data needed to serialize the target object.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public override sealed void GetObjectData( SerializationInfo info, StreamingContext context )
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
[InformationLinkDataSource Class](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)