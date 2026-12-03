# SerializationContextGetPersistingVersion Method

| SerializationContextGetPersistingVersion Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the[PersistenceVersionAttribute](T_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute.md)defining in which version the document is being saved.

            This method is intended to be called by the GetObjectData method during serialization.
When the document is saved in compatibility mode the document graph and all objects in it are serialized twice, first with the intention of saving the latest version and then saving an earlier version that can be opened by an earlier version of TIBCO Spotfire. An object that needs to adapt its persisted data so that the saved file can be interpreted by an earlier version of the associated class can switch on the value returned by this method.
Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static PersistenceVersionAttribute GetPersistingVersion( StreamingContext context )
```

##### Parameters
contextType:System.Runtime.SerializationStreamingContextThe context passed to the GetObjectData method during serialization.
##### Return Value
Type:[PersistenceVersionAttribute](T_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute.md)A[PersistenceVersionAttribute](T_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute.md)instance.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SerializationContext Class](T_Spotfire_Dxp_Framework_Persistence_SerializationContext.md)[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)