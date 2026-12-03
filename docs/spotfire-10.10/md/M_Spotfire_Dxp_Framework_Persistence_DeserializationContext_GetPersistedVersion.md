# DeserializationContextGetPersistedVersion Method

| DeserializationContextGetPersistedVersion Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the persisted version of the object of the specifiedtypedeserialized from the specifiedinfo.Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DeserializationContext Class](T_Spotfire_Dxp_Framework_Persistence_DeserializationContext.md)[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)