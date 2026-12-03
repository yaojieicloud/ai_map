# ScriptParameterCollection Class

| ScriptParameterCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the parameters that a script expects when it executes.

            These are the formal parameters of the script.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ScriptingScriptParameterCollectionNamespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ImmutableAttribute] [NotPersistedAttribute] public sealed class ScriptParameterCollection : ISerializable, IEnumerable<ScriptParameter>, IEnumerable
```

The ScriptParameterCollection type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ScriptParameterCollection](M_Spotfire_Dxp_Application_Scripting_ScriptParameterCollection__ctor.md) | Initializes a new instance of the ScriptParameterCollection class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Application_Scripting_ScriptParameterCollection_Count.md) | Gets a value that represents the number of script parameters in this collection. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals](M_Spotfire_Dxp_Application_Scripting_ScriptParameterCollection_Equals.md) | Determines whether the specified Object, is equal to this instance. Note - for this implementation, two collections are considered equal if they contain the same key value pairs, regardless of the ordering of the keys.(OverridesObjectEquals(Object).) |
|   | [GetEnumerator](M_Spotfire_Dxp_Application_Scripting_ScriptParameterCollection_GetEnumerator.md) | Gets an enumerator for the items in this collection. |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Scripting_ScriptParameterCollection_GetHashCode.md) | Gets the Hash Code for this ScriptParameterCollection. This function will return the same value for two collections that contain the same elements, independent of the order of the items(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasParameterWithName](M_Spotfire_Dxp_Application_Scripting_ScriptParameterCollection_HasParameterWithName.md) | Does this ScriptParameterCollection contain a parameter with the supplied name? |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Application_Scripting_ScriptParameterCollection_System_Collections_IEnumerable_GetEnumerator.md) | Gets an enumerator for the items in this collection. |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Scripting_ScriptParameterCollection_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)