# DeserializationContextGetPersistedVersion Method

| DeserializationContextGetPersistedVersion Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the persisted version of the object of the specifiedtypedeserialized from the specifiedinfo.Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DeserializationContext Class](T_Spotfire_Dxp_Framework_Persistence_DeserializationContext.md)[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)