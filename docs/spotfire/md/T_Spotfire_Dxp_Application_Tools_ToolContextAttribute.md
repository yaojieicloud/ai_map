# ToolContextAttribute Class

| ToolContextAttribute Class | Spotfire 15.1 API Reference |
| --- | --- |
Use this attribute to mark a class in order to enable tools to use it

            as their context.
## Inheritance Hierarchy

---
SystemObjectSystemAttributeSpotfire.Dxp.Application.ToolsToolContextAttributeNamespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[AttributeUsageAttribute(AttributeTargets.Class)] public sealed class ToolContextAttribute : Attribute
```

The ToolContextAttribute type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ToolContextAttribute](M_Spotfire_Dxp_Application_Tools_ToolContextAttribute__ctor.md) | Initializes a new instance of the ToolContextAttribute class. |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)