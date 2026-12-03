# ImmutableEmbeddedResource Class

| ImmutableEmbeddedResource Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a resource that can owned by the document and embedded in the DXP file.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.PersistenceImmutableEmbeddedResourceNamespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ImmutableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class ImmutableEmbeddedResource : ISerializable
```

The ImmutableEmbeddedResource type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ImmutableEmbeddedResource(ActionStream)](M_Spotfire_Dxp_Framework_Persistence_ImmutableEmbeddedResource__ctor.md) | Initializes a new instance of the ImmutableEmbeddedResource class. |
|   | [ImmutableEmbeddedResource(String, ActionStream)](M_Spotfire_Dxp_Framework_Persistence_ImmutableEmbeddedResource__ctor_1.md) | Initializes a new instance of the ImmutableEmbeddedResource class. |
|   | [ImmutableEmbeddedResource(String, Stream)](M_Spotfire_Dxp_Framework_Persistence_ImmutableEmbeddedResource__ctor_2.md) | Initializes a new instance of the ImmutableEmbeddedResource class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Name](P_Spotfire_Dxp_Framework_Persistence_ImmutableEmbeddedResource_Name.md) | Gets the name of the resource. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Framework_Persistence_ImmutableEmbeddedResource_GetObjectData.md) | Gets the object data. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [OpenRead](M_Spotfire_Dxp_Framework_Persistence_ImmutableEmbeddedResource_OpenRead.md) | Opens a stream from this ImmutableEmbeddedResource for reading. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)