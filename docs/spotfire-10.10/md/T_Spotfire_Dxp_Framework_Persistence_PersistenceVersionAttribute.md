# PersistenceVersionAttribute Class

| PersistenceVersionAttribute Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Used to markup the persistence version of a class in order to 

            support the writing of backwards compatible classes.
## Inheritance Hierarchy

---
SystemObjectSystemAttributeSpotfire.Dxp.Framework.PersistencePersistenceVersionAttributeNamespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[AttributeUsageAttribute(AttributeTargets.Class|AttributeTargets.Struct|AttributeTargets.Enum|AttributeTargets.Interface, AllowMultiple = false, Inherited = false)] public sealed class PersistenceVersionAttribute : Attribute
```

The PersistenceVersionAttribute type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [PersistenceVersionAttribute](M_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute__ctor.md) | Initializes a new instance of the PersistenceVersionAttribute class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [MajorVersion](P_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute_MajorVersion.md) | Gets the major version. |
|   | [MinorVersion](P_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute_MinorVersion.md) | Gets the minor version. |
|   | TypeId | When implemented in a derived class, gets a unique identifier for this Attribute.(Inherited fromAttribute.) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals](M_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute_Equals.md) | Returns a value that indicates whether this instance is equal to a specified object.(OverridesAttributeEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute_GetHashCode.md) | Returns the hash code for this instance.(OverridesAttributeGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsDefaultAttribute](M_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute_IsDefaultAttribute.md) | When overridden in a derived class, indicates whether the value of this instance is the default value for the derived class.(OverridesAttributeIsDefaultAttribute.) |
|   | [ToString](M_Spotfire_Dxp_Framework_Persistence_PersistenceVersionAttribute_ToString.md) | Returns a String that represents the current Object.(OverridesObjectToString.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | _AttributeGetIDsOfNames | Maps a set of names to a corresponding set of dispatch identifiers.(Inherited fromAttribute.) |
|   | _AttributeGetTypeInfo | Retrieves the type information for an object, which can be used to get the type information for an interface.(Inherited fromAttribute.) |
|   | _AttributeGetTypeInfoCount | Retrieves the number of type information interfaces that an object provides (either 0 or 1).(Inherited fromAttribute.) |
|   | _AttributeInvoke | Provides access to properties and methods exposed by an object.(Inherited fromAttribute.) |
Top
## Remarks

---
During deserialization of a[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md), 

            the persistence version of the serialized 

            type can be retreived by calling[GetPersistedVersion(SerializationInfo, StreamingContext, Type)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetPersistedVersion.md).

            By inspecting this object, the deserialization code can determine what values to 

            expect in the serialized format and thus what to deserialize.
Make sure to increment the persistence version of a class whenever the fields that it serializes change in any way. This includes addition and removal the serialized fields as well as changes of name and type.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)