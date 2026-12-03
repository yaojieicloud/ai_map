# NotPersistedAttribute Class

| NotPersistedAttribute Class | Spotfire 15.1 API Reference |
| --- | --- |
Used to markup types that are not intended to be persisted when the 

            document is saved to a file.
## Inheritance Hierarchy

---
SystemObjectSystemAttributeSpotfire.Dxp.Framework.PersistenceNotPersistedAttributeNamespace:[Spotfire.Dxp.Framework.Persistence](N_Spotfire_Dxp_Framework_Persistence.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[AttributeUsageAttribute(AttributeTargets.Class|AttributeTargets.Struct|AttributeTargets.Enum, AllowMultiple = false, Inherited = true)] public sealed class NotPersistedAttribute : Attribute
```

The NotPersistedAttribute type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [NotPersistedAttribute](M_Spotfire_Dxp_Framework_Persistence_NotPersistedAttribute__ctor.md) | Initializes a new instance of the NotPersistedAttribute class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | TypeId | When implemented in a derived class, gets a unique identifier for this Attribute.(Inherited fromAttribute.) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Returns a value that indicates whether this instance is equal to a specified object.(Inherited fromAttribute.) |
|   | GetHashCode | Returns the hash code for this instance.(Inherited fromAttribute.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | IsDefaultAttribute | When overridden in a derived class, indicates whether the value of this instance is the default value for the derived class.(Inherited fromAttribute.) |
|   | Match | When overridden in a derived class, returns a value that indicates whether this instance equals a specified object.(Inherited fromAttribute.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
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
An attempt to save a document containing 

            an object of a type that is marked with this attribute fails.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Persistence Namespace](N_Spotfire_Dxp_Framework_Persistence.md)