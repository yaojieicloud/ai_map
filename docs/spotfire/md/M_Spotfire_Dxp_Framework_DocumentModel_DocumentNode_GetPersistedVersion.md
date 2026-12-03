# DocumentNodeGetPersistedVersion Method

| DocumentNodeGetPersistedVersion Method | Spotfire 15.1 API Reference |
| --- | --- |
Can be used in the deserialization constructor to get the persistence version that this class 

            was marked with when it was originally serialized. Will return null 

            if the specified caller type has no correspondence in the serialized informationNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)