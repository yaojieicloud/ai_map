# ImmutableAttribute Class

| ImmutableAttribute Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Types marked with this attribute are considered immutable by the fail-early check that requires 

            that all values used in the document are immutable.IMPORTANT NOTE:Do not mark a type with anImmutableAttributeif the state of an 

            instance of the type can be manipulated after the instance has been constructed. Failure to follow this

            guideline may lead to undo/redo bugs and crashes.
## Inheritance Hierarchy

---
SystemObjectSystemAttributeSpotfire.Dxp.Framework.DocumentModelImmutableAttributeNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[AttributeUsageAttribute(AttributeTargets.Class|AttributeTargets.Struct, AllowMultiple = false, Inherited = false)] public sealed class ImmutableAttribute : Attribute
```

The ImmutableAttribute type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ImmutableAttribute](M_Spotfire_Dxp_Framework_DocumentModel_ImmutableAttribute__ctor.md) | Initializes a new instance of the ImmutableAttribute class. |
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
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)