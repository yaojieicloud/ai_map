# ScriptDefinition Class

| ScriptDefinition Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a script and some metadata such as the language and formal parameters.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ScriptingScriptDefinitionNamespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ImmutableAttribute] [NotPersistedAttribute] public sealed class ScriptDefinition : ISerializable
```

The ScriptDefinition type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_Description.md) | Gets a description of this script suitable for displaying to the user. |
|   | [Language](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_Language.md) | Gets the language of this script. |
|   | [Name](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_Name.md) | Gets the name of this script. |
|   | [Parameters](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_Parameters.md) | Gets the formal parameters of this script. |
|   | [ScriptCode](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_ScriptCode.md) | Gets the code for this script. |
|   | [WrapInTransaction](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_WrapInTransaction.md) | Gets a value indicating whether the script should be executed in a transaction or not. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Scripting_ScriptDefinition_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)