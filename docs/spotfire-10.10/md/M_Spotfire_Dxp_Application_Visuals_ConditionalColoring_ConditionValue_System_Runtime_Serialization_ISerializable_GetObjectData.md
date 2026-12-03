# ConditionValueISerializableGetObjectData Method

| ConditionValueISerializableGetObjectData Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Populates aSerializationInfowith the data needed to serialize the target object.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ConditionValue Structure](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)