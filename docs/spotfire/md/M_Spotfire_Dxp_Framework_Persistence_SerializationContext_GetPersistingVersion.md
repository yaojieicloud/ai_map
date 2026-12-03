# SerializationContextGetPersistingVersion Method

| SerializationContextGetPersistingVersion Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the[PersistenceVersionAttribute](T_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute.md)defining in which version the document is being saved.

            This method is intended to be called by the GetObjectData method during serialization.
When the document is saved in compatibility mode the document graph and all objects in it are serialized twice, first with the intention of saving the latest version and then saving an earlier version that can be opened by an earlier version of Spotfire. An object that needs to adapt its persisted data so that the saved file can be interpreted by an earlier version of the associated class can switch on the value returned by this method.
Namespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SerializationContext Class](T_Spotfire_Dxp_Framework_Persistence_SerializationContext.md)[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)