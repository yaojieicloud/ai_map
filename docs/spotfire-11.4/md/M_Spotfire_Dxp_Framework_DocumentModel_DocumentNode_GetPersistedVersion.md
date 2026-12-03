# DocumentNodeGetPersistedVersion Method

| DocumentNodeGetPersistedVersion Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Can be used in the deserialization constructor to get the persistence version that this class 

            was marked with when it was originally serialized. Will return null 

            if the specified caller type has no correspondence in the serialized informationNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected PersistenceVersionAttribute GetPersistedVersion( SerializationInfo info, StreamingContext context, Type type )
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoThe serialization info.contextType:System.Runtime.SerializationStreamingContextThe streaming context.typeType:SystemTypeThe caller type. IMPORTANT: Do not usethis.GetType(), usetypeof(MyClass)instead if called in MyClass.
##### Return Value
Type:[PersistenceVersionAttribute](T_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute.md)PersistenceVersionAttribute, or null if the specified caller type has no correspondence in the 

            serialized information.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)