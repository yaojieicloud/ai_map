# DeserializationContextGetPersistedVersion Method

| DeserializationContextGetPersistedVersion Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the persisted version of the object of the specifiedtypedeserialized from the specifiedinfo.Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public PersistenceVersionAttribute GetPersistedVersion( SerializationInfo info, Type type )
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoThe info.typeType:SystemTypeThe type.
##### Return Value
Type:[PersistenceVersionAttribute](T_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute.md)The persisted version.
## Remarks

---
This method returns null if the serialized data was not associated to the specifiedtype. 

            This occurs for example whentypeis a new Type in 

            the middle of the inheritance hierarchy that has been added after the serialized data was constructed.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DeserializationContext Class](T_Spotfire_Dxp_Framework_Persistence_DeserializationContext.md)[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)