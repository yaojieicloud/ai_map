# DocumentNodeGetPersistedVersion Method

| DocumentNodeGetPersistedVersion Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Can be used in the deserialization constructor to get the persistence version that this class 

            was marked with when it was originally serialized. Will return null 

            if the specified caller type has no correspondence in the serialized informationNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)