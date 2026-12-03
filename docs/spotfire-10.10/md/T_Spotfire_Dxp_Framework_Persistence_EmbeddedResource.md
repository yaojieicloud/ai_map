# EmbeddedResource Class

| EmbeddedResource Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents an resource that is embedded in the DXP file.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.PersistenceEmbeddedResourceNamespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class EmbeddedResource : ISerializable
```

The EmbeddedResource type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [EmbeddedResource](M_Spotfire_Dxp_Framework_Persistence_EmbeddedResource__ctor.md) | Initializes a new instance of the EmbeddedResource class. |
|   | [EmbeddedResource(String)](M_Spotfire_Dxp_Framework_Persistence_EmbeddedResource__ctor_1.md) | Initializes a new instance of the EmbeddedResource class. |
|   | [EmbeddedResource(String, String)](M_Spotfire_Dxp_Framework_Persistence_EmbeddedResource__ctor_2.md) | Initializes a new instance of the EmbeddedResource class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Name](P_Spotfire_Dxp_Framework_Persistence_EmbeddedResource_Name.md) | Gets the name. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Finalize](M_Spotfire_Dxp_Framework_Persistence_EmbeddedResource_Finalize.md) | Destructor that removes any temporary file.(OverridesObjectFinalize.) |
|   | [GetObjectData](M_Spotfire_Dxp_Framework_Persistence_EmbeddedResource_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [OpenRead](M_Spotfire_Dxp_Framework_Persistence_EmbeddedResource_OpenRead.md) | Opens a stream from this EmbeddedResource for reading. |
|   | [OpenWrite](M_Spotfire_Dxp_Framework_Persistence_EmbeddedResource_OpenWrite.md) | Opens a stream to this EmbeddedResource for writing. |
|   | [SetUniqueIdentifier](M_Spotfire_Dxp_Framework_Persistence_EmbeddedResource_SetUniqueIdentifier.md) | Sets the unique identifier of this instance. Used to determine equality between instances. If two EmbeddedResource objects are serialized with the same unique identifier, only the contents from one of them will be written to the dxp archive. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Use and serialize an instance of this object to store data in the DXP file when the analysis is saved.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)