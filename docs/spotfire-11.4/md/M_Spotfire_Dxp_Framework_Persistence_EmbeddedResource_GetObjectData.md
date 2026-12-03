# EmbeddedResourceGetObjectData Method

| EmbeddedResourceGetObjectData Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Populates aSerializationInfowith the data needed to serialize the target object.Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void GetObjectData( SerializationInfo info, StreamingContext context )
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoTheSerializationInfoto populate with data.contextType:System.Runtime.SerializationStreamingContextThe destination (seeStreamingContext) for this serialization.
##### Implements
ISerializableGetObjectData(SerializationInfo, StreamingContext)
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[EmbeddedResource Class](T_Spotfire_Dxp_Framework_Persistence_EmbeddedResource.md)[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)