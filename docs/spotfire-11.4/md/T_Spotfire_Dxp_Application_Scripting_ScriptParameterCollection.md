# ScriptParameterCollection Class

| ScriptParameterCollection Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents the parameters that a script expects when it executes.

            These are the formal parameters of the script.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ScriptingScriptParameterCollectionNamespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[SerializableAttribute] [FriendVisibleAttribute(true)] [ImmutableAttribute] [NotPersistedAttribute] public sealed class ScriptParameterCollection : ISerializable, IEnumerable<ScriptParameter>, IEnumerable
```

The ScriptParameterCollection type exposes the following members.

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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Application_Scripting_ScriptParameterCollection_GetEnumerator.md) | Gets an enumerator for the items in this collection. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)